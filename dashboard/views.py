from django.shortcuts import render
from churn.models import CustomerPrediction
from django.db.models import Count, Avg

from django.db.models.functions import TruncMonth

def dashboard_view(request):
    # Churn vs Not Churn
    churn_counts = (
        CustomerPrediction.objects.values("prediction")
        .annotate(count=Count("id"))
        .order_by("prediction")
    )
    churn_labels = ["Not Churn", "Churn"]
    churn_data = [0, 0]
    for entry in churn_counts:
        churn_data[entry["prediction"]] = entry["count"]

    # Avg monthly charges
    avg_charges = (
        CustomerPrediction.objects.values("prediction")
        .annotate(avg=Avg("monthly_charges"))
        .order_by("prediction")
    )
    avg_data = [0, 0]
    for entry in avg_charges:
        avg_data[entry["prediction"]] = round(entry["avg"], 2)

    # Monthly churn trend
    monthly_data = (
        CustomerPrediction.objects.annotate(month=TruncMonth("created_at"))
        .values("month", "prediction")
        .annotate(count=Count("id"))
        .order_by("month")
    )

    trend_labels = []
    churn_trend = []
    non_churn_trend = []

    month_map = {}
    for entry in monthly_data:
        month = entry["month"].strftime("%b %Y")
        if month not in month_map:
            month_map[month] = {"churn": 0, "non_churn": 0}
        if entry["prediction"] == 1:
            month_map[month]["churn"] = entry["count"]
        else:
            month_map[month]["non_churn"] = entry["count"]

    for month, values in month_map.items():
        trend_labels.append(month)
        churn_trend.append(values["churn"])
        non_churn_trend.append(values["non_churn"])

    context = {
        "churn_labels": churn_labels,
        "churn_data": churn_data,
        "avg_data": avg_data,
        "trend_labels": trend_labels,
        "churn_trend": churn_trend,
        "non_churn_trend": non_churn_trend,
    }
    return render(request, "dashboard/dashboard.html", context)














import csv
import pandas as pd
from django.http import HttpResponse

from django.utils.dateparse import parse_date

def get_filtered_queryset(request):
    """Helper function to filter by churn status + date range"""
    qs = CustomerPrediction.objects.all()

    # Filter by churn status
    churn_status = request.GET.get("churn")  # "1", "0", or None
    if churn_status in ["0", "1"]:
        qs = qs.filter(prediction=int(churn_status))

    # Filter by date range
    start_date = request.GET.get("start_date")
    end_date = request.GET.get("end_date")
    if start_date:
        qs = qs.filter(created_at__date__gte=parse_date(start_date))
    if end_date:
        qs = qs.filter(created_at__date__lte=parse_date(end_date))

    return qs


def export_churn_csv(request):
    """Export churn predictions as CSV"""
    qs = get_filtered_queryset(request)

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="churn_report.csv"'

    writer = csv.writer(response)
    writer.writerow(["Customer ID", "Prediction", "Probability", "Tenure", "Monthly Charges", "Total Charges", "Created At"])

    for obj in qs:
        writer.writerow([
            obj.id,
            "Churn" if obj.prediction == 1 else "Not Churn",
            obj.probability,
            obj.tenure,
            obj.monthly_charges,
            obj.total_charges,
            obj.created_at.strftime("%Y-%m-%d %H:%M:%S"),
        ])

    return response


def export_churn_excel(request):
    """Export churn predictions as Excel"""
    qs = get_filtered_queryset(request).values(
        "id", "prediction", "probability", "tenure",
        "monthly_charges", "total_charges", "created_at"
    )

    df = pd.DataFrame(qs)
    if not df.empty:
        df["prediction"] = df["prediction"].map({0: "Not Churn", 1: "Churn"})
        df["created_at"] = df["created_at"].astype(str)

    response = HttpResponse(content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    response["Content-Disposition"] = 'attachment; filename="churn_report.xlsx"'
    df.to_excel(response, index=False)
    return response
