from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import ProjectForm
from .models import Project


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
        Project,
        id=project_id,
        owner=request.user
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