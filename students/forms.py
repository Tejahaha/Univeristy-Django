from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'id_number', 'year', 'branch']

    def clean_email(self):
        email = self.cleaned_data['email']
        if not email.endswith('@gmail.com'):
            raise forms.ValidationError('Email address must end with @gmail.com')
        return email

    def clean_year(self):
        year = self.cleaned_data['year']
        if year<1 or year>4:
            raise forms.ValidationError('Year must be between 1 and 4')
        return year

    def clear(self):
        cleaned_data = super().clean()
        year=cleaned_data['year']
        branch=cleaned_data['branch']

        if year==4 and branch.lower() == 'biotech':
            raise forms.ValidationError('cant be in 4th year Biotech')
        return cleaned_data