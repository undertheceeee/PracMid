from django.contrib import admin
from .models import Job, JobApplication

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('job_title', 'min_offer', 'max_offer', 'location')
    search_fields = ('job_title', 'location')

admin.site.register(JobApplication)
