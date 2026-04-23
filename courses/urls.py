from django.urls import path
from . import views

urlpatterns = [
    path('', views.courses_view, name='courses'),
    path('<int:pk>/', views.course_detail, name='course_detail'),
]
