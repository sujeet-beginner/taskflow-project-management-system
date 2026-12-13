from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import ProjectForm, ProjectMembersForm
from .models import Project
from django.db import models


@login_required
def create_project(request):

    if request.method == "POST":
        form = ProjectForm(request.POST)

        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()

            return redirect("dashboard")

    else:
        form = ProjectForm()

    return render(request, "projects/create_project.html", {"form": form})

@login_required
def project_detail(request, project_id):
    project = get_object_or_404(
    Project.objects.filter(
        models.Q(owner=request.user) |
        models.Q(members=request.user)
    ).distinct(),
    id=project_id
)

    return render(
        request,
        "projects/project_detail.html",
        {"project": project}
    )

@login_required
def edit_project(request, project_id):

    project = get_object_or_404(
        Project,
        id=project_id,
        owner=request.user
    )

    if request.method == "POST":
        form = ProjectForm(request.POST, instance=project)

        if form.is_valid():
            form.save()
            return redirect("project_detail", project_id=project.id)

    else:
        form = ProjectForm(instance=project)

    return render(
        request,
        "projects/edit_project.html",
        {
            "form": form,
            "project": project
        }
    )

@login_required
def delete_project(request, project_id):

    project = get_object_or_404(
        Project,
        id=project_id,
        owner=request.user
    )

    if request.method == "POST":
        project.delete()
        return redirect("dashboard")

    return render(
        request,
        "projects/delete_project.html",
        {"project": project}
    )


@login_required
def manage_project_members(request, project_id):

    project = get_object_or_404(
        Project,
        id=project_id,
        owner=request.user
    )

    if request.method == "POST":
        form = ProjectMembersForm(request.POST, instance=project)

        if form.is_valid():
            form.save()

            return redirect(
                "project_detail",
                project_id=project.id
            )

    else:
        form = ProjectMembersForm(instance=project)

    return render(
        request,
        "projects/manage_project_members.html",
        {
            "form": form,
            "project": project
        }
    )