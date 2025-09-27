from django import forms

class PredictionForm(forms.Form):
    tenure = forms.IntegerField(label="Tenure (months)", min_value=1)
    monthly_charges = forms.FloatField(label="Monthly Charges")
    total_charges = forms.FloatField(label="Total Charges")
