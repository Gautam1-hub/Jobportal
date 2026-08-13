from django.urls import path
from . import views


urlpatterns = [

    path(
        '',
        views.home,
        name='home'
    ),

    path(
        'jobs/',
        views.job_list,
        name='job_list'
    ),

    path(
        'jobs/<int:job_id>/',
        views.job_detail,
        name='job_detail'
    ),

    path(
        'company/create/',
        views.create_company,
        name='create_company'
    ),

    path(
        'job/create/',
        views.create_job,
        name='create_job'
    ),
    path(
    'my-jobs/',
    views.my_jobs,
    name='my_jobs'
),
    path(
    'job/<int:job_id>/edit/',
    views.edit_job,
    name='edit_job'
),
    path(
    'job/<int:job_id>/delete/',
    views.delete_job,
    name='delete_job'
),

]