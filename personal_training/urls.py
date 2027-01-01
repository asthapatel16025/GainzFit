from django.urls import path
from . import views

urlpatterns = [
    path('', views.training_list, name='training_list'),
    path('book/', views.book_training, name='book_training'),
]