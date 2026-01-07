from django import forms
from django.contrib.auth.models import User
from django.contrib.auth import authenticate

class RegisterForm(forms.ModelForm):
    username = forms.CharField(label='Username',max_length=255,required=True)
    email= forms.CharField(label="Email",required=True)
    password = forms.CharField(label='Password',widget=forms.PasswordInput,max_length=100,required=True)
    password_confirm = forms.CharField(label="Confirm Passoword",widget=forms.PasswordInput,max_length=100,required=True)
    
    class Meta:
        model = User
        fields =['username','password','email',]
    
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password_confirm = cleaned_data.get('password_confirm')
        
        if password and password_confirm and password !=password_confirm:
            raise forms.ValidationError('Confirm password is Incorrect')

class LoginForm(forms.Form):
    username = forms.CharField(label='Username',max_length=255,required=True)
    password = forms.CharField(label='Password',max_length=100,widget=forms.PasswordInput,required=True)

    def clean(self):
        cleaned_data = super().clean()
        username = cleaned_data.get('username')
        password = cleaned_data.get('password')
        if username and password:
            user = authenticate(username=username,password=password)
            if user is None:
                raise forms.ValidationError('invalid username and password')
