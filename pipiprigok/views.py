from django.shortcuts import render
from django.views.generic import ListView
# Create your views here.
from .models import blog

class HomeView(ListView):
    model = blog
    template_name = 'home.html'
    context_object_name = 'blogs'
    Blog = blog.objects.all()
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['blogs'] = self.Blog
        return context

