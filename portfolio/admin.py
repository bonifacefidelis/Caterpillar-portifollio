from django.contrib import admin
from .models import DiagnosticCase, RebuildSpec, CommissioningProject, ContactMessage


@admin.register(DiagnosticCase)
class DiagnosticCaseAdmin(admin.ModelAdmin):
    list_display = ['machine_model', 'issue_title', 'category', 'order']
    list_filter = ['category']
    list_editable = ['order']
    search_fields = ['machine_model', 'issue_title']


@admin.register(RebuildSpec)
class RebuildSpecAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'order']
    list_filter = ['category']
    list_editable = ['order']


@admin.register(CommissioningProject)
class CommissioningProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'label', 'order']
    list_editable = ['order']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'company', 'email', 'enquiry_type', 'submitted_at']
    readonly_fields = ['submitted_at']
    ordering = ['-submitted_at']
