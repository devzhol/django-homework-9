from django.urls import re_path
from . import views

urlpatterns = [

    # Главная страница списка задач
    re_path(r'^tasks/$', views.tasks_home, name='tasks_home'),

    # Просмотр задачи по ID
    re_path(r'^tasks/(?P<task_id>[0-9]+)/$', views.task_detail, name='task_detail'),

    # Фильтр задач по статусу
    re_path(
        r'^tasks/status/(?P<status>completed|active|new)/$',
        views.task_status,
        name='task_status'
    ),

    # Задачи по дате
    re_path(
        r'^tasks/date/(?P<year>[0-9]{4})/(?P<month>[0-9]{2})/$',
        views.task_date,
        name='task_date'
    ),
]