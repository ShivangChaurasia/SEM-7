from django import forms

class RegistrationForm(forms.Form):
    name = forms.CharField(min_length=3,max_length=50)
    email = forms.EmailField(required=True)
    age = forms.IntegerField(min_value=18, max_value=60)
    phone = forms.CharField(min_length=10,max_length=10, required=False)
    username = forms.CharField(min_length=3,max_length=50)
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

class LoginForm(forms.Form):
    username = forms.CharField(min_length=3,max_length=50)
    password = forms.CharField(widget=forms.PasswordInput)
