from django.urls import path
from todo_app.views import Home, Add, Edit, Delete

urlpatterns = [ path('', Home.as_view()),
    path('add/', Add.as_view()),
    path('edit/<int:pk>/', Edit.as_view()),
    path('delete/<int:pk>/', Delete.as_view()),]
