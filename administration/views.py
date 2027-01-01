from django.shortcuts import render, redirect
from .models import GymInformation
from .forms import GymInformationForm


def gym_information(request):
    information = GymInformation.objects.first()
    return render(
        request, 'administration/gym_information.html', {
            'information': information
        }
    )


def update_gym_information(request):
    information = GymInformation.objects.first()

    if request.method == 'POST':
        form = GymInformationForm(request.POST, instance=information)

        if form.is_valid():
            form.save()
            return redirect('gym_information')
    else:
        form = GymInformationForm(instance=information)

    return render(
        request, 'administration/update_gym_information.html', {
            'form': form
        }
    )


from django.shortcuts import render

# Create your views here.
