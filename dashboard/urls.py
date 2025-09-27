from django.urls import path
from .views import *
urlpatterns = [
    path("", dashboard_view, name="dashboard"),
    path("export/csv/", export_churn_csv, name="export_churn_csv"),
    path("export/excel/",export_churn_excel, name="export_churn_excel"),
]
