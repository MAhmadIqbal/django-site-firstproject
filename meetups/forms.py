from django import forms
class RegistrationForm(forms.Form): 
    class Meta: 
        email = forms.EmailField(label='Your email', required=True)