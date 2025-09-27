from django.urls import path
from .views import PredictView, predict_form_view

urlpatterns = [
    path("predict/", PredictView.as_view(), name="predict_api"),  # API
    path("predict-form/", predict_form_view, name="predict_form"),  # UI
]
