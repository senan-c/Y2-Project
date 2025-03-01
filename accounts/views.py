from django.shortcuts import render
from django.views.generic import TemplateView, CreateView
from .models import Profile
from .forms import CustomUserCreationForm
from django.urls import reverse_lazy

class ProfileView(TemplateView):
    model = Profile
    template_name = 'registration/profile.html'

class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'
