from django import forms
from django.forms import ModelForm
from .models import CreateModel

class CreateForm(forms.ModelForm):
    title=forms.CharField(widget=forms.TextInput(attrs={"class":"form-control"}))
    amount=forms.IntegerField(widget=forms.NumberInput(attrs={"min":0,
    "class":"form-control"}))
    description=forms.CharField(widget=forms.Textarea(attrs={"class":"form-control"}))
    class Meta:
        model = CreateModel
        fields = "__all__"
