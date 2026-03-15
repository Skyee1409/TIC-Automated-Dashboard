from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
from .models import Task

def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST' and request.user.is_superuser:
        # Admin adding a new task
        title = request.POST.get('title')
        description = request.POST.get('description')
        assigned_to_id = request.POST.get('assigned_to')
        deadline = request.POST.get('deadline')
        
        assigned_user = get_object_or_404(User, id=assigned_to_id)
        Task.objects.create(
            title=title,
            description=description,
            assigned_to=assigned_user,
            manager=request.user,
            deadline=deadline
        )
        messages.success(request, "Task created successfully!")
        return redirect('dashboard')

    tasks = Task.objects.all() if request.user.is_superuser else Task.objects.filter(assigned_to=request.user)
    users = User.objects.filter(is_superuser=False) # For assignment dropdown

    total_tasks = tasks.count()
    completed_tasks = tasks.filter(status='Completed').count()
    pending_tasks = tasks.filter(status='Pending').count()
    overdue_tasks = tasks.filter(status='Overdue').count()
    ongoing_tasks = tasks.filter(status='Ongoing').count()

    context = {
        'tasks': tasks,
        'users': users,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        'overdue_tasks': overdue_tasks,
        'ongoing_tasks': ongoing_tasks,
    }
    return render(request, 'tasks/dashboard.html', context)

def delete_task(request, pk):
    if request.user.is_superuser:
        task = get_object_or_404(Task, pk=pk)
        task.delete()
        messages.success(request, "Task deleted successfully!")
    return redirect('dashboard')

def update_progress(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.user == task.assigned_to or request.user.is_superuser:
        if request.method == 'POST':
            new_progress = request.POST.get('progress')
            task.progress = new_progress
            task.save()
            messages.success(request, f"Progress updated to {new_progress}%")
    return redirect('dashboard')

def login_view(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(username=u, password=p)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'tasks/login.html', {'error': 'Invalid username or password!'})
    return render(request, 'tasks/login.html')

def user_logout(request):
    logout(request)
    return redirect('login')

def live_dashboard(request):
    # This dashboard is visible to everyone (no login required)
    tasks = Task.objects.all()
    context = {
        'total_tasks': tasks.count(),
        'completed_tasks': tasks.filter(status='Completed').count(),
        'pending_tasks': tasks.filter(status='Pending').count(),
        'overdue_tasks': tasks.filter(status='Overdue').count(),
        'ongoing_tasks': tasks.filter(status='Ongoing').count(),
        'tasks': tasks,
    }
    return render(request, 'tasks/live.html', context)
from django.http import JsonResponse

def live_dashboard_api(request):
    """API for Live Dashboard to fetch data without reloading the page"""
    tasks = Task.objects.all()
    
    data = {
        'total_tasks': tasks.count(),
        'completed_tasks': tasks.filter(status='Completed').count(),
        'ongoing_tasks': tasks.filter(status='Ongoing').count(),
        'pending_tasks': tasks.filter(status='Pending').count(),
        'overdue_tasks': tasks.filter(status='Overdue').count(),
    }
    return JsonResponse(data)
