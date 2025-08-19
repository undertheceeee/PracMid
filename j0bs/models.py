from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError


class Job(models.Model):
    job_title = models.CharField(max_length=100)
    job_description = models.TextField()
    min_offer = models.DecimalField(max_digits=10, decimal_places=2)
    max_offer = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(max_length=100)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def __str__(self):
        return self.job_title

def validate_resume_file(value):
    valid_extensions = ['.pdf', '.doc', '.docx']
    import os
    ext = os.path.splitext(value.name)[1].lower()
    if ext not in valid_extensions:
        raise ValidationError("Only PDF, DOC, and DOCX files are allowed.")

    if value.size > 5 * 1024 * 1024:
        raise ValidationError("Resume file size must be under 5MB.")

class JobApplication(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    job = models.ForeignKey('j0bs.Job', on_delete=models.CASCADE)
    applied_date = models.DateTimeField(auto_now_add=True)
    resume = models.FileField(upload_to="resumes/", validators=[validate_resume_file])

    def __str__(self):
        return f"{self.user.username} applied for {self.job.job_title}"

