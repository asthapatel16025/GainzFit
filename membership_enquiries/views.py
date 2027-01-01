from django.shortcuts import render, redirect
from .forms import MembershipEnquiryForm

# Create your views here.
def membership_enquiry(request):
    if request.method == 'POST':
        form = MembershipEnquiryForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = MembershipEnquiryForm()

    return render(request, 'membership_enquiries/enquiry.html', {'form': form})