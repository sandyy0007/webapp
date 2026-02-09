from django.urls import path
from .views import upload_csv, get_summary, get_history, generate_report

urlpatterns = [
    path('upload/', upload_csv, name='upload'),
    path('summary/', get_summary, name='summary'),
    path('history/', get_history, name='history'),
    path('report/', generate_report, name='report'),
]
