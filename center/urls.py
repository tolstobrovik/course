from django.urls import path
from .views import CourseCrud

urlpatterns = [
    path('courses/', CourseCrud.as_view()),        
    path('courses/<int:pk>/', CourseCrud.as_view()),
]