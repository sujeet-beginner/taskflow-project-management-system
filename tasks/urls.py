
from django.urls import path
from . import views


urlpatterns = [
    path(
        "projects/<int:project_id>/create/",
        views.create_task,
        name="create_task"
    ),

    path(
        "tasks/<int:task_id>/edit/",
        views.edit_task,
        name="edit_task"
    ),

    path(
        "tasks/<int:task_id>/delete/",
         views.delete_task,
         name="delete_task"
    ),

]
