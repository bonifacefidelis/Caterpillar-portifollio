from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .models import DiagnosticCase, RebuildSpec, CommissioningProject, ContactMessage
from .forms import ContactForm


def home(request):
    return render(request, 'portfolio/home.html')


def troubleshooting(request):
    category = request.GET.get('cat', 'all')
    cases = DiagnosticCase.objects.all()
    if category != 'all':
        cases = cases.filter(category=category)

    category_choices = DiagnosticCase.CATEGORY_CHOICES
    return render(request, 'portfolio/troubleshooting.html', {
        'cases': cases,
        'active_cat': category,
        'category_choices': category_choices,
    })


def rebuilds(request):
    tab = request.GET.get('tab', 'engines')
    valid_tabs = ['engines', 'trans', 'pumps']
    if tab not in valid_tabs:
        tab = 'engines'

    specs_by_tab = {
        'engines': RebuildSpec.objects.filter(category='engines'),
        'trans': RebuildSpec.objects.filter(category='trans'),
        'pumps': RebuildSpec.objects.filter(category='pumps'),
    }
    tab_labels = {
        'engines': 'Engine Overhauls',
        'trans': 'Powertrain & Transmissions',
        'pumps': 'Hydraulic Pumps',
    }

    return render(request, 'portfolio/rebuilds.html', {
        'specs': specs_by_tab[tab],
        'active_tab': tab,
        'tab_labels': tab_labels,
    })


def commissioning(request):
    projects = CommissioningProject.objects.all()
    return render(request, 'portfolio/commissioning.html', {
        'projects': projects,
    })


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Message sent. I'll respond within 24 hours.")
            return redirect('contact')
    else:
        form = ContactForm()

    return render(request, 'portfolio/contact.html', {'form': form})
