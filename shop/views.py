from django.http import HttpResponse


# Главная страница задач
def tasks_home(request):
    return HttpResponse("Список задач")


# Просмотр задачи по id
def task_detail(request, task_id):
    return HttpResponse(f"Задача №{task_id}")


# Задачи по статусу
def task_status(request, status):
    return HttpResponse(f"Статус задач: {status}")


# Задачи по дате
def task_date(request, year, month):
    return HttpResponse(f"Задачи за {month}.{year}")