from django.shortcuts import render, get_object_or_404
from django.views.generic import TemplateView, CreateView
from .models import Profile
from django.contrib.auth import login
from django.contrib.auth.models import Group
from .forms import CustomUserCreationForm
from django.urls import reverse_lazy

def profile_detail(request, profile_id):
    profile = get_object_or_404(Profile, id=profile_id)
    return render(request, 'templates/registration/profile.html', {'profile':profile})

class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('shop:home')

    def form_valid(self, form):
        response = super().form_valid(form)

        customer_group, created = Group.objects.get_or_create(name='Customer')
        self.object.groups.add(customer_group)

        login(self.request, self.object)
        return response
    
