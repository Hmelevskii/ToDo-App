from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from todo_app.models import Task

class Home(ListView):
    model = Task
    template_name = 'index.html'

class Add(CreateView):
    model = Task
    fields = ['title']
    template_name = 'add.html'
    success_url = '/'

class Edit(UpdateView):
    model = Task
    fields = ['title', 'content']
    template_name = 'edit.html'
    success_url = '/'

class Delete(DeleteView):
    model = Task
    template_name = 'delete.html'
    success_url = '/'






# Create your views here.
