from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from .models import Project, Task
from django.forms.models import model_to_dict
from .forms import TaskForm, ProjectForm

# Create your views here.

def hello(request, username):
    print(username)
    return HttpResponse("<h1>Hello %s</h1>" % username)

def index(request):
    title = 'Welcome to Django Course'
    return render(request, 'index.html', {'title': title})

def about(request):
    name = 'said'
    return render(request, 'about.html', {'name': name})

# --- PROJECTS ---

def projects(request):
    projects = Project.objects.all()
    return render(request, 'projects/projects.html', {'projects': projects})

def project_detail(request, id):
    project = get_object_or_404(Project, id=id)
    tasks = Task.objects.filter(project_id=id)
    return render(request, 'projects/detail.html', {'project': project, 'tasks': tasks})

def create_project(request):
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('projects')
    else:
        form = ProjectForm()
    return render(request, 'projects/create_project.html', {'form': form, 'title': 'Create a new Project'})

def update_project(request, id):
    project = get_object_or_404(Project, id=id)
    if request.method == "POST":
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            return redirect('projects')
    else:
        form = ProjectForm(instance=project)
    return render(request, 'projects/create_project.html', {'form': form, 'title': f'Update Project: {project.name}', 'is_update': True, 'project': project})

def delete_project(request, id):
    project = get_object_or_404(Project, id=id)
    if request.method == "POST":
        project.delete()
        return redirect('projects')
    return render(request, 'projects/delete_project.html', {'project': project})


# --- TASKS ---

def tasks(request):
    tasks = Task.objects.select_related('project').all()
    return render(request, 'tasks/tasks.html', {'tasks': tasks})

def task_detail(request, id):
    task = get_object_or_404(Task, id=id)
    return render(request, 'tasks/detail.html', {'task': task})

def create_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tasks')
    else:
        form = TaskForm()
    return render(request, 'tasks/create_task.html', {'form': form, 'title': 'Create a new task'})

def update_task(request, id):
    task = get_object_or_404(Task, id=id)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('tasks')
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/create_task.html', {'form': form, 'title': f'Update Task: {task.title}', 'is_update': True, 'task': task})

def delete_task(request, id):
    task = get_object_or_404(Task, id=id)
    if request.method == "POST":
        task.delete()
        return redirect('tasks')
    return render(request, 'tasks/delete_task.html', {'task': task})

def toggle_task(request, id):
    task = get_object_or_404(Task, id=id)
    task.done = not task.done
    task.save()
    return redirect('tasks')
