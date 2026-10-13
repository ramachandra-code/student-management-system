from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = [
            'name',
            'roll_number',
            'email',
            'department',
            'year'
        ]

    # Validate Student Name
    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()

        if not name:
            raise forms.ValidationError(
                "Student name cannot be empty."
            )

        if not all(char.isalpha() or char.isspace() for char in name):
            raise forms.ValidationError(
                "Student name must contain only letters and spaces."
            )

        return name

    # Validate Roll Number
    def clean_roll_number(self):
        roll_number = self.cleaned_data.get('roll_number', '').strip()

        if not roll_number:
            raise forms.ValidationError(
                "Roll number cannot be empty."
            )

        if Student.objects.filter(
            roll_number=roll_number
        ).exclude(pk=self.instance.pk).exists():

            raise forms.ValidationError(
                "A student with this roll number already exists."
            )

        return roll_number

    # Validate Email
    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip().lower()

        if Student.objects.filter(
            email__iexact=email
        ).exclude(pk=self.instance.pk).exists():

            raise forms.ValidationError(
                "A student with this email already exists."
            )

        return email

    # Validate Academic Year
    def clean_year(self):
        year = self.cleaned_data.get('year')

        if year is None:
            raise forms.ValidationError(
                "Academic year is required."
            )

        if year not in [1, 2, 3, 4]:
            raise forms.ValidationError(
                "Academic year must be between 1 and 4."
            )

        return year