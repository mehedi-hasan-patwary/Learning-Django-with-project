from django.db.models.signals import post_save,pre_save,m2m_changed,post_delete
from django.dispatch import receiver
from django.core.mail import send_mail
from tasks.models import Task,Employee


@receiver(post_save, sender=Task)
def notify_task_creation(sender,created, instance,**kwargs):
     print('sender',sender)
     print("instance",instance)
     print(kwargs)
     print(created)
     if created:
          
        instance.is_completed=True
        instance.save()
    


@receiver(m2m_changed, sender=Task.assigned_to.through)
def notify_employees_on_task_creation(sender, instance, action, pk_set, **kwargs):

    if action == 'post_add' and pk_set:

        assigned_emails = Employee.objects.filter(
            id__in=pk_set
        ).values_list('email', flat=True)

        send_mail(
            "New Task Assigned",
            f"You have been assigned to the task: {instance.title}",
            "mehedi501245@gmail.com",
            list(assigned_emails)
        )



@receiver(post_delete,sender=Task)

def delete_associate_details(sender,instance,**kwargs):
     if instance.details:
          print(isinstance)
          instance.details.delete()



