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
    asset=models.ImageField(upload_to='tasks_asset',blank=True,null=True)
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
    asset=models.ImageField(upload_to='task',blank=True,null=True)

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


