from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from jobs.models import Job
from .models import Application
from .forms import ApplicationForm,ApplicationStatusForm


def apply_job(request, job_id):

    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.profile.role != 'jobseeker':
        return redirect('home')

    job = get_object_or_404(
        Job,
        id=job_id,
        is_active=True
    )

    already_applied = Application.objects.filter(
        job=job,
        applicant=request.user
    ).exists()

    if already_applied:
        messages.info(
            request,
            'You have already applied for this job.'
        )

        return redirect(
            'job_detail',
            job_id=job.id
        )

    if request.method == 'POST':

        form = ApplicationForm(request.POST)

        if form.is_valid():

            application = form.save(commit=False)

            application.job = job
            application.applicant = request.user

            application.save()

            messages.success(
                request,
                'Your application has been submitted successfully.'
            )

            return redirect(
                'job_detail',
                job_id=job.id
            )

    else:

        form = ApplicationForm()

    return render(
        request,
        'applications/apply_job.html',
        {
            'form': form,
            'job': job
        }
    )
def my_applications(request):

    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.profile.role != 'jobseeker':
        return redirect('home')

    applications = Application.objects.filter(
        applicant=request.user
    ).select_related(
        'job',
        'job__company'
    ).order_by('-applied_at')

    return render(
        request,
        'applications/my_applications.html',
        {
            'applications': applications
        }
    )   
def job_applicants(request, job_id):

    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.profile.role != 'employer':
        return redirect('home')

    job = get_object_or_404(
        Job,
        id=job_id,
        company__owner=request.user
    )

    applications = Application.objects.filter(
        job=job
    ).select_related(
        'applicant',
        'applicant__profile'
    ).order_by('-applied_at')

    return render(
        request,
        'applications/job_applicants.html',
        {
            'job': job,
            'applications': applications
        }
    )   
def update_application_status(request, application_id):

    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.profile.role != 'employer':
        return redirect('home')

    application = get_object_or_404(
        Application,
        id=application_id,
        job__company__owner=request.user
    )

    if request.method == 'POST':

        form = ApplicationStatusForm(
            request.POST,
            instance=application
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Application status updated successfully.'
            )

            return redirect(
                'job_applicants',
                job_id=application.job.id
            )

    else:

        form = ApplicationStatusForm(
            instance=application
        )

    return render(
        request,
        'applications/update_status.html',
        {
            'form': form,
            'application': application
        }
    )    