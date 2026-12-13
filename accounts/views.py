from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm, UserProfileForm
from projects.models import Project


def register(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")

    else:
        form = CustomUserCreationForm()

    return render(request, "accounts/register.html", {"form": form})


@login_required
def dashboard(request):

    my_projects = Project.objects.filter(
        owner=request.user
    )

    joined_projects = Project.objects.filter(
        members=request.user
    ).exclude(
        owner=request.user
    )

    return render(
        request,
        "accounts/dashboard.html",
        {
            "my_projects": my_projects,
            "joined_projects": joined_projects,
        }
    )


@login_required
def edit_profile(request):
    if request.method == "POST":
        form = UserProfileForm(request.POST, instance=request.user)

        if form.is_valid():
            form.save()
            return redirect("dashboard")

    else:
        form = UserProfileForm(instance=request.user)

    return render(request, "accounts/edit_profile.html", {"form": form})