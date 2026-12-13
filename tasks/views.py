
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db import models
from projects.models import Project
from .models import Task
from .forms import TaskForm


@login_required
def create_task(request, project_id):

    project = get_object_or_404(
        Project.objects.filter(
            models.Q(owner=request.user) |
            models.Q(members=request.user)
        ).distinct(),
     id=project_id
    )

    if request.method == "POST":
        form = TaskForm(request.POST, project=project)

        if form.is_valid():
            task = form.save(commit=False)
            task.project = project
            task.save()

            return redirect("project_detail", project_id=project.id)

    else:
        form = TaskForm(project=project)

    return render(
        request,
        "tasks/create_task.html",
        {
            "form": form,
            "project": project
        }
    )



@login_required
def edit_task(request, task_id):

    task = get_object_or_404(
        Task.objects.filter(
            models.Q(project__owner=request.user) |
            models.Q(
                assigned_to=request.user,
                project__members=request.user
            )
        ).distinct(),
        id=task_id
    )

    if request.method == "POST":
        form = TaskForm(
            request.POST,
            instance=task,
            project=task.project
        )

        if form.is_valid():
            form.save()

            return redirect(
                "project_detail",
                project_id=task.project.id
            )

    else:
        form = TaskForm(
            instance=task,
            project=task.project
        )

    return render(
        request,
        "tasks/edit_task.html",
        {
            "form": form,
            "task": task
        }
    )





@login_required
def delete_task(request, task_id):

    task = get_object_or_404(
        Task,
        id=task_id,
        project__owner=request.user
    )

    if request.method == "POST":
        project_id = task.project.id
        task.delete()

        return redirect(
            "project_detail",
            project_id=project_id
        )

    return render(
        request,
        "tasks/delete_task.html",
        {"task": task}
    )
