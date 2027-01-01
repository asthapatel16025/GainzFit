from django import forms
from .models import MembershipEnquiry

class MembershipEnquiryForm(forms.ModelForm):
    class Meta:
        model = MembershipEnquiry
        fields = ['name', 'email', 'phone', 'message']