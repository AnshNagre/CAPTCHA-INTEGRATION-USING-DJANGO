from django import forms
from captcha.fields import CaptchaField

class StudentForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        label="Full Name",
        widget=forms.TextInput(attrs={'placeholder': 'Enter your full name'})
    )
    email = forms.EmailField(
        label="Email Address",
        widget=forms.EmailInput(attrs={'placeholder': 'Enter your email'})
    )
    phone = forms.CharField(
        max_length=15,
        label="Phone Number",
        widget=forms.TextInput(attrs={'placeholder': 'Enter your phone number'})
    )
    dob = forms.DateField(
        label="Date of Birth",
        widget=forms.DateInput(attrs={'type': 'date'})
    )
    gender = forms.ChoiceField(
        choices=[('M', 'Male'), ('F', 'Female'), ('O', 'Other')],
        widget=forms.RadioSelect,
        label="Gender"
    )
    course = forms.ChoiceField(
        choices=[
            ('bsc_cs', 'B.Sc Computer Science'),
            ('bca', 'BCA'),
            ('btech', 'B.Tech'),
            ('msc', 'M.Sc'),
            ('mba', 'MBA'),
        ],
        label="Course"
    )
    address = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 3, 'placeholder': 'Enter your address'}),
        label="Address"
    )
    captcha = CaptchaField(label="Security Check")
