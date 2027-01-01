from django.urls import path
from . import views

urlpatterns = [
    path('', views.gym_information, name='gym_information'),
    path('update/', views.update_gym_information, name='update_gym_information'),
]