from django.shortcuts import render, redirect
from .models import FitnessProgram
from .forms import FitnessProgramForm


def program_list(request):
    programs = FitnessProgram.objects.all()
    return render(
        request, 'fitness_programs/program_list.html', {
            'programs': programs
        }
    )


def add_program(request):
    if request.method == 'POST':
        form = FitnessProgramForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('program_list')
    else:
        form = FitnessProgramForm()

    return render(
        request, 'fitness_programs/add_program.html', {
            'form': form
        }
    )


from django.shortcuts import render

# Create your views here.
