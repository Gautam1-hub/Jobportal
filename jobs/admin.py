from django.contrib import admin
from .models import Company, Category, Job


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'location',
        'owner',
    )

    search_fields = (
        'name',
        'location',
    )

    list_filter = (
        'location',
    )


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        'name',
    )

    search_fields = (
        'name',
    )


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'company',
        'category',
        'location',
        'job_type',
        'salary',
        'is_active',
        'created_at',
    )

    list_filter = (
        'job_type',
        'is_active',
        'category',
    )

    search_fields = (
        'title',
        'location',
        'company__name',
    )

    list_editable = (
        'is_active',
    )

    ordering = (
        '-created_at',
    )