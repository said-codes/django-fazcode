from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('hello/<str:username>', views.hello, name='hello'),
    path('about/', views.about, name='about'),
    
    # Project routes
    path('projects/', views.projects, name='projects'),
    path('projects/create/', views.create_project, name='create_project'),
    path('projects/<int:id>/', views.project_detail, name='project_detail'),
    path('projects/<int:id>/update/', views.update_project, name='update_project'),
    path('projects/<int:id>/delete/', views.delete_project, name='delete_project'),
    
    # Task routes
    path('tasks/', views.tasks, name='tasks'),
    path('tasks/create/', views.create_task, name='create_task'),
    path('tasks/<int:id>/', views.task_detail, name='task_detail'),
    path('tasks/<int:id>/update/', views.update_task, name='update_task'),
    path('tasks/<int:id>/delete/', views.delete_task, name='delete_task'),
    path('tasks/<int:id>/toggle/', views.toggle_task, name='toggle_task'),
]
