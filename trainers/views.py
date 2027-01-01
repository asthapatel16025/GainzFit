from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Trainer
from .forms import TrainerForm


def trainer_list(request):
    trainers = Trainer.objects.all()
    return render(request, 'trainers/trainer_list.html', {'trainers': trainers})


def add_trainer(request):
    if request.method == 'POST':
        form = TrainerForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('trainer_list')
    else:
        form = TrainerForm()

    return render(request, 'trainers/add_trainer.html',  {'form': form})