from django.db import models
from django.db.models.signals import post_save,pre_save,m2m_changed,post_delete
from django.dispatch import receiver
from django.core.mail import send_mail

# Create your models here.

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    def __str__(self):
        return self.name

class Task(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('IN_PROGRESS', 'In Progress'),
        ('COMPLETED', 'Completed')
    ]
    project = models.ForeignKey(
    "Project",
    on_delete=models.CASCADE,
    default=1)
    def __str__(self):
            return self.title
        
    
    assigned_to = models.ManyToManyField(Employee,related_name='tasks')
    title = models.CharField(max_length=250)
    description = models.TextField()
    due_date = models.DateField()
    status=models.CharField(max_length=15,choices=STATUS_CHOICES,default="PENDING")
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)





class TaskDetail(models.Model):
    HIGH = 'H'
    MEDIUM = 'M'
    LOW = 'L'

    PRIORITY_OPTIONS = (
        (HIGH, 'High'),
        (MEDIUM, 'Medium'),
        (LOW, 'Low'),
    )

    task = models.OneToOneField(
        Task,
        on_delete=models.DO_NOTHING,related_name='details'  
    )

    assigned_to = models.CharField(max_length=100)

    priority = models.CharField(
        max_length=1,
        choices=PRIORITY_OPTIONS,
        default=LOW
    )
    notes=models.TextField(blank=True,null=True)

    def __str__(self):
        return f"Details form Task {self.task.title}"



class Project(models.Model):
    name = models.CharField(max_length=100)
    start_date = models.DateField()
    description=models.TextField(blank=True,null=True)

    def __str__(self):
            return self.name


#signals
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



