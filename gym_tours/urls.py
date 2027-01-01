from django.urls import path
from . import views

urlpatterns = [
    path('', views.gym_tour_list, name='gym_tour_list'),
    path('book/', views.book_gym_tour, name='book_gym_tour'),
]