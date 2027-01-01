from django.urls import path
from . import views

urlpatterns = [
    path('enquiry/', views.membership_enquiry, name='membership_enquiry'),
]