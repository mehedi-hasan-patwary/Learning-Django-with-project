from django.urls import path
from tasks.views import manager_dashboard,user_dashboard,test_2,test_3,create_task,create_task_2,view_task,view_task_2,view_task_3,related_data_query
from . import views
# urlpatterns = [
#  path('manager-dashboard/',manager_dashboard),
#  path('user-dashboard/',user_dashboard),
#  path('test_2/',test_2),
#  path('test_3/',test_3),
#  path('create-task/',create_task),
#  path("create-task-2/",create_task_2),
#  path('view_task/',view_task),
#  path('view_task_2/',view_task_2),
#  path('view_task_3/',view_task_3),
#  path('related_query/',related_data_query),
# path('manager-dashboard/',views.manager_dashboard,name='manager-dashboard'),


# ]


urlpatterns = [
    path('manager-dashboard/', views.manager_dashboard, name='manager-dashboard'),
    path('user-dashboard/', views.user_dashboard),
    path('test_2/', views.test_2),
    path('test_3/', views.test_3),
    path('create-task/', views.create_task),
    path('create-task-2/', views.create_task_2),
    path('view_task/', views.view_task),
    path('view_task_2/', views.view_task_2),
    path('view_task_3/', views.view_task_3),
    path('related_query/', views.related_data_query),

    # Task Details Page
    path('task-details/<int:task_id>/', views.task_details, name='task_details'),
]

