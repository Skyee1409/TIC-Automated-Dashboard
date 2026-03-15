from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('live/', views.live_dashboard, name='live_dashboard'),
    path('api/live/', views.live_dashboard_api, name='live_dashboard_api'),
    path('task/delete/<int:pk>/', views.delete_task, name='delete_task'),
    path('task/update/<int:pk>/', views.update_progress, name='update_progress'),
]
