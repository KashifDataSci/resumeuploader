
from django import forms
from .models import Resume
from .choices import CITY_CHOICES

class ResumeApplicationForm(forms.ModelForm):
    
    job_preference_city = forms.MultipleChoiceField(
        label="Job Preference Cities",
        choices=CITY_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=True
    )

    date_of_birth = forms.DateField(
        label="Date of Birth",
        widget=forms.DateInput(attrs={"type": "date"})
    )
    
    class Meta:
        model = Resume
        fields = ['name', 'date_of_birth', 'email', 'locality', 'city', 
                  'state', 'job_preference_city', 'profile_image', 'resume']
    
    def save(self, commit=True):

        instance = super().save(commit=False)
        

        cities = self.cleaned_data.get('job_preference_city', [])
        instance.job_preference_city = ','.join(cities)
        
        if commit:
            instance.save()
        
        return instance