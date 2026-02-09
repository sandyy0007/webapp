import pandas as pd
import matplotlib.pyplot as plt
from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from django.http import HttpResponse
from django.core.files.storage import default_storage
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Equipment, EquipmentUpload
from .serializers import EquipmentSerializer, EquipmentUploadSerializer, SummarySerializer

@api_view(['POST'])
@permission_classes([AllowAny])
def upload_csv(request):
    if 'file' not in request.FILES:
        return Response({"error": "No file provided"}, status=status.HTTP_400_BAD_REQUEST)

    file = request.FILES['file']
    file_path = default_storage.save(file.name, file)

    try:
        df = pd.read_csv(default_storage.path(file_path))
        required_columns = ['Equipment Name', 'Type', 'Flowrate', 'Pressure', 'Temperature']
        if not all(col in df.columns for col in required_columns):
            return Response({"error": "CSV must contain columns: Equipment Name, Type, Flowrate, Pressure, Temperature"}, status=status.HTTP_400_BAD_REQUEST)

        # Clear previous data
        Equipment.objects.all().delete()

        # Save new data
        for _, row in df.iterrows():
            Equipment.objects.create(
                name=row['Equipment Name'],
                type=row['Type'],
                flowrate=row['Flowrate'],
                pressure=row['Pressure'],
                temperature=row['Temperature']
            )

        # Calculate summary
        summary = {
            'total_count': len(df),
            'average_flowrate': df['Flowrate'].mean(),
            'average_pressure': df['Pressure'].mean(),
            'average_temperature': df['Temperature'].mean(),
            'equipment_types': df['Type'].value_counts().to_dict()
        }

        # Save upload record
        EquipmentUpload.objects.create(
            file_name=file.name,
            summary=summary
        )

        return Response({
            "message": "File uploaded successfully",
            "summary": summary
        }, status=status.HTTP_201_CREATED)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_summary(request):
    equipments = Equipment.objects.all()
    if not equipments:
        return Response({"error": "No data available"}, status=status.HTTP_404_NOT_FOUND)

    df = pd.DataFrame(list(equipments.values()))
    summary = {
        'total_count': len(df),
        'average_flowrate': df['flowrate'].mean(),
        'average_pressure': df['pressure'].mean(),
        'average_temperature': df['temperature'].mean(),
        'equipment_types': df['type'].value_counts().to_dict()
    }

    serializer = SummarySerializer(summary)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([AllowAny])
def get_history(request):
    uploads = EquipmentUpload.objects.all()[:5]  # Last 5 uploads
    serializer = EquipmentUploadSerializer(uploads, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([AllowAny])
def generate_report(request):
    equipments = Equipment.objects.all()
    if not equipments:
        return Response({"error": "No data available"}, status=status.HTTP_404_NOT_FOUND)

    df = pd.DataFrame(list(equipments.values()))

    # Create PDF
    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)

    p.drawString(100, 750, "Chemical Equipment Parameter Report")
    p.drawString(100, 720, f"Total Equipment: {len(df)}")
    p.drawString(100, 700, f"Average Flowrate: {df['flowrate'].mean():.2f}")
    p.drawString(100, 680, f"Average Pressure: {df['pressure'].mean():.2f}")
    p.drawString(100, 660, f"Average Temperature: {df['temperature'].mean():.2f}")

    y = 640
    p.drawString(100, y, "Equipment Types:")
    for eq_type, count in df['type'].value_counts().items():
        y -= 20
        p.drawString(120, y, f"{eq_type}: {count}")

    p.showPage()
    p.save()

    buffer.seek(0)
    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="equipment_report.pdf"'
    return response
