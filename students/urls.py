from django.urls import path
from .views import student_list, student_detail , student_create

app_name = 'students'

urlpatterns = [
    path('', student_list, name='list'),
    path('<int:pk>/', student_detail, name='detail'),
    path('create/', student_create, name='create'),

]
