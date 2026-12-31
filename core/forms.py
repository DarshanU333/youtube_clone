from django import forms
class login(forms.Form):
    user_name=forms.CharField()
    password=forms.CharField(widget=forms.PasswordInput)