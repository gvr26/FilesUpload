from django import forms
from .models import *

class ProfileForm(forms.ModelForm):
    fname = forms.CharField(max_length=50, label='First Name')
    lname = forms.CharField(max_length = 50, label='Last Name')
    tech = forms.CharField(max_length=200, label='Known Technologies')
    doc = forms.FileField(label = 'Upload Resume')
    class Meta:
        model = profiles
        fields = '__all__'

class SearchForm(forms.Form):
    profile_id = forms.IntegerField()
