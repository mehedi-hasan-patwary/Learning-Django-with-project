from django.shortcuts import render
from django.http import HttpResponse
from tasks.forms import TaskForm,TaskModelForm,TaskDetailModelForm
from tasks.models import Employee, Task, TaskDetail, Project
# from tasks.models import *
from datetime import date
from django.db.models import Q,Count,Max,Min,Avg

from django.shortcuts import render, get_object_or_404


# Create your views here.

def manager_dashboard(request):
    tasks=Task.objects.select_related('details').prefetch_related('assigned_to').all()
    
    #getting task count
    # total_task = tasks.count()
    # completed_task = Task.objects.filter(status="COMPLETED").count()
    # in_progress_task = Task.objects.filter(status='IN_PROGRESS').count()
    # pending_task = Task.objects.filter(status="PENDING").count()
    
    type = request.GET.get('type', 'all')

    counts = Task.objects.aggregate(
        total=Count('id'),

        completed=Count('id', filter=Q(status='COMPLETED')),
        in_progress=Count('id',filter=Q(status='IN_PROGRESS')),
        pending=Count('id',filter=Q(status='PENDING'))

    )

    # Retriving task data

    base_query = Task.objects.select_related(
        'details').prefetch_related('assigned_to')

    if type == 'completed':
        tasks = base_query.filter(status='COMPLETED')
    elif type == 'in-progress':
        tasks = base_query.filter(status='IN_PROGRESS')
    elif type == 'pending':
        tasks = base_query.filter(status='PENDING')
    elif type == 'all':
        tasks = base_query.all()

    context={

        "tasks":tasks,
        "counts":counts
    }

    return render(request, "dashboard/manager-dashboard.html",context)


def user_dashboard(request):
    return render(request, "dashboard/user-dashboard.html")

def test_2(request):
    return render(request,'test_2.html')

def test_3(request):
    names = ["Mahmud", "Ahamed", "John", "Mr. X"]
    count = 0
    for name in names:
        count += 1
    context = {
        "names": names,
        "age": 23,
        "count": count
    }
    return render(request, 'test_3.html', context)


def create_task(request):
    return render(request,'task_form.html')

# def create_task_2(request):
#     form = TaskModelForm()

#     if request.method == "POST":
#         form = TaskModelForm(request.POST)
#         task_detail_form=TaskDetailModelForm(request.POST,request.FILES)

#         if form.is_valid():
#             form.save()
#             return render(request, 'task_4.html', {
#                 "form": form,
#                 "message": "Task added successfully"
#             })

#     context = {"form": form}
#     return render(request, 'task_4.html', context)

def create_task_2(request):

    form = TaskModelForm()

    if request.method == "POST":
        form = TaskModelForm(request.POST, request.FILES)  # Changed

        if form.is_valid():
            form.save()

            return render(request, 'task_4.html', {
                "form": form,
                "message": "Task added successfully"
            })

    context = {"form": form}
    return render(request, 'task_4.html', context)

def update_task_(request):
    # employees=Employee.objects.all()
    form=TaskModelForm()


    if request.method == "POST":
        form = TaskModelForm(request.POST,)
        if form.is_valid():
            form.save()
            return render(request, 'task_4.html', {"form": form, "message": "task added successfully"})





    context={"form":form}
    return render(request,'task_4.html',context)


def view_task(request):
    #getting all data
    tasks=Task.objects.all()
   #for a specific task
    task_3=Task.objects.get(id=1)

    first_task=Task.objects.first()
    pending_task_1=Task.objects.filter(status='PENDING')
    return render(request, "show_task.html", {"tasks": tasks,"task3":task_3,"first_task":first_task,"task_4":pending_task_1})


# def view_task_3(request):
#     pending_task_1=Task.objects.filter(status='PENDING')
#     return render(request, "show_task.html", {"tasks_4":pending_task_1})


#filter
def view_task_2(request):
    pending_task=Task.objects.filter(status='PENDING')
    return render(request, "show_task_2.html", {"tasks_5":pending_task})


def view_task_3(request):
    # """Show the task that contain word paper"""
    # tasks=Task.objects.filter(title__icontains="w")
    # return render(request, "show_task_3.html", {"tasks_6":tasks})
    
    tasks=Task.objects.filter(Q(status="PENDING")|Q(status="IN_PROGRESS"))
    return render(request, "show_task_3.html", {"tasks_6":tasks})


"""Related Data Queries""" 

def related_data_query(request):
    
    tasks = Task.objects.select_related('details').all()
    
    """ prefetch_related (reverse Foreignkey, manytomany)"""
   
    return render(request, "related_query.html", {"tasks": tasks})



#nicher gulo gpt:

def task_details(request, task_id):

    task = get_object_or_404(
        Task.objects.select_related('details', 'project').prefetch_related('assigned_to'),
        id=task_id
    )

    # Get TaskDetail if it exists
    try:
        details = task.details
    except TaskDetail.DoesNotExist:
        details = None

    context = {
        "task": task,
        "details": details,
    }

    return render(request, 'task-details.html', context)