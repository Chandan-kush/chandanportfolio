from django import forms
from .models import Contect

class ContectForm(forms.ModelForm):
    class Meta:
        model = Contect
        fields = "__all__"