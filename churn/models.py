from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class CustomerPrediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    tenure = models.IntegerField()
    monthly_charges = models.FloatField()
    total_charges = models.FloatField()
    prediction = models.IntegerField()  # 0 = No churn, 1 = Churn
    probability = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Customer Prediction {self.id} - Churn: {self.prediction}"
