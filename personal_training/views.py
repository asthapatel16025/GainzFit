from django.shortcuts import render, redirect
from .models import PersonalTraining
from .forms import PersonalTrainingForm


def training_list(request):
    sessions = PersonalTraining.objects.all()
    return render(request, 'personal_training/training_list.html', {
        'sessions': sessions
    })


def book_training(request):
    if request.method == 'POST':
        form = PersonalTrainingForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('training_list')
    else:
        form = PersonalTrainingForm()

    return render(request, 'personal_training/book_training.html', {
        'form': form
    })