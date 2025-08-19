from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views.generic import UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q
from django.contrib import messages
from .models import Job, JobApplication
from .forms import JobForm
from django.http import HttpResponse

def jobs_list(request):
    return render(request, 'jobs/jobs_list.html')

    if query:
        jobs = jobs.filter(
            Q(job_title__icontains=query) |
            Q(job_description__icontains=query) |
            Q(location__icontains=query)
        )

    return render(request, 'jobs/jobs_list.html', {'jobs': jobs})

@login_required(login_url='/admin/login/')
def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    user = request.user

    if user.is_admin:
        applicants = JobApplication.objects.filter(job=job)
        return render(request, 'jobs/job_detail_admin.html', {
            'job': job,
            'applicants': applicants
        })
    else:
        return render(request, 'jobs/job_detail_user.html', {
            'job': job
        })

class JobUpdateView(UpdateView):
    model = Job
    form_class = JobForm
    template_name = 'jobs/job_update.html'
    success_url = reverse_lazy('job_list')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_admin:
            return redirect('/admin/login/')
        return super().dispatch(request, *args, **kwargs)

class JobDeleteView(DeleteView):
    model = Job
    template_name = 'jobs/job_confirm_delete.html'
    success_url = reverse_lazy('job_list')

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_admin:
            return redirect('/admin/login/')
        return super().dispatch(request, *args, **kwargs)

@login_required(login_url='/admin/login/')
def apply_for_job(request, pk):
    job = get_object_or_404(Job, pk=pk)
    user = request.user

    if user.is_admin:
        messages.error(request, "Admins cannot apply for jobs.")
    else:
        existing = JobApplication.objects.filter(user=user, job=job)
        if existing.exists():
            messages.warning(request, "You have already applied for this job.")
        else:
            JobApplication.objects.create(
                user=user,
                job=job,
                resume=request.FILES.get('resume')  # assuming file upload in form
            )
            messages.success(request, "You have successfully applied for this job.")

    return redirect('job_detail', pk=pk)

def home(request):
    return HttpResponse("Welcome to the homepage!")