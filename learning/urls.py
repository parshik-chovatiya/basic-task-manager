from django.contrib import admin
from django.urls import path
from tasks.views import task_list,update_task,delete_task

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',task_list,name='task_list'),
    path('update/<int:pk>',update_task,name='update_task'),
    path('delete/<int:pk>',delete_task,name='delete_task')
]
