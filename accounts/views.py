from django.shortcuts import render
from django.views.generic import TemplateView
from .models import Profile

class ProfileView(TemplateView):
    model = Profile
    template_name = 'registration/profile.html'
