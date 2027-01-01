from django.shortcuts import render, redirect
from .models import GymTour
from .forms import GymTourForm


def gym_tour_list(request):
    tours = GymTour.objects.all()
    return render(
        request, 'gym_tours/tour_list.html', {
            'tours': tours
        }
    )


def book_gym_tour(request):
    if request.method == 'POST':
        form = GymTourForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('gym_tour_list')
    else:
        form = GymTourForm()

    return render(
        request, 'gym_tours/book_tour.html', {
            'form': form
        }
    )


from django.shortcuts import render

# Create your views here.
