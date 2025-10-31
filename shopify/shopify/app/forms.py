from django import forms
from .models import *
class UserForm(forms.ModelForm):
    class Meta:
        model=User
        fields='__all__'
    def clean(self):
        data=super().clean()
        name=data.get('username')
        users = User.objects.all()
        for user in users:
            if name == user.username:
                raise forms.ValidationError('username already exist use another')



class login_form(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','password']

    def clean(self):
        data=super().clean()
        user=data.get('username')
        pwd=data.get('password')
        try:
            User.objects.get(username=user,password=pwd)
        except:
            raise forms.ValidationError('invalid username or password')
class Address_Form(forms.ModelForm):
    class Meta:
        model=address
        exclude=['user']
class Product_Form(forms.ModelForm):
    CATEGORY_CHOICES = [
        ('tech', 'Technology'),
        ('sports', 'Sports'),
        ('fashion', 'Fashion'),
        ('music', 'Music'),
    ]
    class Meta:
        model=Product
        fields='__all__'
    category = forms.ChoiceField(choices=CATEGORY_CHOICES)
class OrderForm(forms.Form):
    class Meta:
        model=Order
        exclude=['status']