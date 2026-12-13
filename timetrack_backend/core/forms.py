from django import forms

class PdfReportForm(forms.Form):
    hasiera_data = forms.DateField(label="Hasiera data", widget=forms.DateInput(attrs={'type': 'date'}))
    amaiera_data = forms.DateField(label="Amaiera data", widget=forms.DateInput(attrs={'type': 'date'}))