from django.db.models.signals import pre_save
from django.dispatch import receiver
from .models import Task

@receiver(pre_save, sender=Task)
def update_task_status(sender, instance, **kwargs):
    """
    Automatically update task status based on progress before saving.
    """
    if instance.progress == 100:
        instance.status = 'Completed'
    elif instance.progress > 0 and instance.progress < 100:
        # Mark as Ongoing only if not already Overdue
        if instance.status != 'Overdue':
            instance.status = 'Ongoing'
    elif instance.progress == 0:
        # Reset to Pending if progress is 0 and not Overdue
        if instance.status != 'Overdue':
            instance.status = 'Pending'
