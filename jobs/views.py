from django.shortcuts import render,redirect,get_object_or_404
from .models import Job
from .models import Company,Category
from .forms import CompanyForm,JobForm
from django.core.paginator import Paginator


def home(request):
    return render(request, 'home.html')


def job_list(request):

    query = request.GET.get('q', '')
    location = request.GET.get('location', '')
    job_type = request.GET.get('job_type', '')
    category = request.GET.get('category', '')

    jobs = Job.objects.filter(
        is_active=True
    ).order_by('-created_at')

    if query:
        jobs = jobs.filter(
            title__icontains=query
        )

    if location:
        jobs = jobs.filter(
            location__icontains=location
        )

    if job_type:
        jobs = jobs.filter(
            job_type=job_type
        )

    if category:
        jobs = jobs.filter(
            category_id=category
        )

    paginator = Paginator(jobs, 5)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {
        'jobs': page_obj,
        'page_obj': page_obj,

        'query': query,
        'location': location,
        'job_type': job_type,
        'category': category,

        'job_types': Job.JOB_TYPE_CHOICES,
        'categories': Category.objects.all(),
    }

    return render(
        request,
        'jobs/job_list.html',
        context
    )
def job_detail(request, job_id):

    job = get_object_or_404(
        Job,
        id=job_id,
        is_active=True
    )

    return render(
        request,
        'jobs/job_detail.html',
        {
            'job': job
        }
    )

    return render(request, 'jobs/job_detail.html', context)
def create_company(request):

    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.profile.role != 'employer':
        return redirect('home')

    if request.method == 'POST':

        form = CompanyForm(request.POST)

        if form.is_valid():

            company = form.save(commit=False)

            company.owner = request.user

            company.save()

            return redirect('employer_dashboard')

    else:

        form = CompanyForm()

    return render(
        request,
        'jobs/create_company.html',
        {'form': form}
    )
def create_job(request):

    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.profile.role != 'employer':
        return redirect('home')

    companies = Company.objects.filter(
        owner=request.user
    )

    if not companies.exists():
        return redirect('create_company')

    if request.method == 'POST':

        form = JobForm(request.POST)

        if form.is_valid():

            job = form.save(commit=False)

            if job.company.owner != request.user:
                return redirect('home')

            job.save()

            return redirect('job_list')

    else:

        form = JobForm()
        form.fields['company'].queryset = companies

    return render(
        request,
        'jobs/create_job.html',
        {'form': form}
    )    
def my_jobs(request):

    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.profile.role != 'employer':
        return redirect('home')

    jobs = Job.objects.filter(
        company__owner=request.user
    ).order_by('-created_at')

    return render(
        request,
        'jobs/my_jobs.html',
        {
            'jobs': jobs
        }
    )  
def edit_job(request, job_id):

    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.profile.role != 'employer':
        return redirect('home')

    job = get_object_or_404(
        Job,
        id=job_id,
        company__owner=request.user
    )

    if request.method == 'POST':

        form = JobForm(
            request.POST,
            instance=job
        )

        if form.is_valid():

            form.save()

            return redirect('my_jobs')

    else:

        form = JobForm(
            instance=job
        )

        form.fields['company'].queryset = Company.objects.filter(
            owner=request.user
        )

    return render(
        request,
        'jobs/edit_job.html',
        {
            'form': form,
            'job': job
        }
    )   
def delete_job(request, job_id):

    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.profile.role != 'employer':
        return redirect('home')

    job = get_object_or_404(
        Job,
        id=job_id,
        company__owner=request.user
    )

    if request.method == 'POST':

        job.delete()

        return redirect('my_jobs')

    return render(
        request,
        'jobs/delete_job.html',
        {
            'job': job
        }
    )