import logging
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .ml_model import predict_churn
from .models import CustomerPrediction
from .serializers import PredictionSerializer
from django.shortcuts import render
from .forms import PredictionForm

logger = logging.getLogger("ml")  # Uses your logging setup

# -------------------------------
# REST API View
# -------------------------------
class PredictView(APIView):
    def post(self, request):
        try:
            # Extract features
            features = {
                "tenure": float(request.data.get("tenure", 0)),
                "monthly_charges": float(request.data.get("monthly_charges", 0)),
                "total_charges": float(request.data.get("total_charges", 0)),
            }
            logger.info(f"Received features for prediction: {features}")

            # Predict
            result = predict_churn(features)
            logger.info(f"Prediction result: {result}")

            # Save to DB
            prediction = CustomerPrediction.objects.create(
                tenure=features["tenure"],
                monthly_charges=features["monthly_charges"],
                total_charges=features["total_charges"],
                prediction=result["churn"],
                probability=result["probability"]
            )

            serializer = PredictionSerializer(prediction)
            return Response(serializer.data, status=status.HTTP_200_OK)

        except Exception as e:
            logger.error(f"Error in PredictView: {e}", exc_info=True)
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


# -------------------------------
# Web Form View
# -------------------------------
def predict_form_view(request):
    result = None

    if request.method == "POST":
        form = PredictionForm(request.POST)
        if form.is_valid():
            features = {
                "tenure": form.cleaned_data["tenure"],
                "monthly_charges": form.cleaned_data["monthly_charges"],
                "total_charges": form.cleaned_data["total_charges"],
            }
            logger.info(f"Form submission features: {features}")

            # Predict
            prediction = predict_churn(features)
            logger.info(f"Form prediction result: {prediction}")

            # Save to DB
            obj = CustomerPrediction.objects.create(
                tenure=features["tenure"],
                monthly_charges=features["monthly_charges"],
                total_charges=features["total_charges"],
                prediction=prediction["churn"],
                probability=prediction["probability"],
            )

            result = prediction
    else:
        form = PredictionForm()

    return render(request, "churn/predict_form.html", {"form": form, "result": result})
