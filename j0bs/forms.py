from django import forms
from .models import Job, JobApplication


class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['job_title', 'job_description', 'min_offer', 'max_offer', 'location']

class JobApplicantForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ['resume']
        widgets = {
            'resume': forms.ClearableFileInput(attrs={
                'accept': '.pdf,.doc,.docx'
            })
        }

    def clean_resume(self):
        resume = self.cleaned_data.get('resume')
        if resume:
            if not resume.name.lower().endswith(('.pdf', '.doc', '.docx')):
                raise forms.ValidationError("Only PDF, DOC, and DOCX files are allowed.")
            if resume.size > 5 * 1024 * 1024:
                raise forms.ValidationError("Resume file size must be under 5MB.")
        return resume



