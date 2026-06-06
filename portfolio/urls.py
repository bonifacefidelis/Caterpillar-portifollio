from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('diagnostics/', views.troubleshooting, name='troubleshooting'),
    path('rebuilds/', views.rebuilds, name='rebuilds'),
    path('commissioning/', views.commissioning, name='commissioning'),
    path('contact/', views.contact, name='contact'),
]
