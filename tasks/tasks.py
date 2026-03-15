from celery import shared_task
from django.utils import timezone
from django.core.mail import send_mail, EmailMessage
from .models import Task
from django.contrib.auth.models import User
from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors

@shared_task
def check_task_deadlines():
    """Find overdue tasks and update their status"""
    now = timezone.now()
    overdue_tasks = Task.objects.filter(deadline__lt=now).exclude(status='Completed')
    
    for task in overdue_tasks:
        task.status = 'Overdue'
        task.save()
        
        # Send email alert to the user
        send_mail(
            subject='⚠️ Alert: Task Overdue!', 
            message=f'Hello {task.assigned_to.username},\n\nYour task "{task.title}" is overdue. Please complete it ASAP!', 
            from_email=None, 
            recipient_list=[task.assigned_to.email]
        )
        
    return f"{overdue_tasks.count()} tasks checked and updated."

@shared_task
def generate_weekly_reports():
    """Generate and send weekly progress reports for each coordinator"""
    coordinators = User.objects.filter(is_superuser=False)
    
    for user in coordinators:
        tasks = Task.objects.filter(assigned_to=user)
        if not tasks.exists():
            continue
            
        # Create PDF
        buffer = BytesIO()
        p = canvas.Canvas(buffer, pagesize=A4)
        width, height = A4
        
        # Header
        p.setFont("Helvetica-Bold", 20)
        p.drawString(100, height - 50, f"Weekly Progress Report - {user.username}")
        p.setFont("Helvetica", 12)
        p.drawString(100, height - 70, f"Generated on: {timezone.now().strftime('%Y-%m-%d %H:%M')}")
        
        # Table Header
        p.line(100, height - 85, 500, height - 85)
        p.setFont("Helvetica-Bold", 12)
        p.drawString(100, height - 100, "Task Title")
        p.drawString(300, height - 100, "Status")
        p.drawString(400, height - 100, "Progress")
        p.line(100, height - 105, 500, height - 105)
        
        # Tasks List
        y = height - 130
        p.setFont("Helvetica", 11)
        for task in tasks:
            p.drawString(100, y, task.title[:30])
            p.drawString(300, y, task.status)
            p.drawString(400, y, f"{task.progress}%")
            y -= 20
            if y < 50: # New page if needed
                p.showPage()
                y = height - 50
        
        p.showPage()
        p.save()
        
        # Send Email with Attachment
        pdf = buffer.getvalue()
        buffer.close()
        
        email = EmailMessage(
            subject=f'📈 TIC: Your Weekly Progress Report - {user.username}',
            body=f'Hi {user.username},\n\nPlease find attached your task progress report for this week.\n\nKeep up the good work!',
            from_email=None,
            to=[user.email],
        )
        email.attach(f'Weekly_Report_{user.username}.pdf', pdf, 'application/pdf')
        email.send()
        
    return f"Reports sent to {coordinators.count()} coordinators."
