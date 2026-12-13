from django import forms
from .models import Project


class ProjectForm(forms.ModelForm):

    class Meta:
        model = Project
        fields = (
            "title",
            "description",
            "status",
            "start_date",
            "due_date",
        )

class ProjectMembersForm(forms.ModelForm):

    class Meta:
        model = Project
        fields = ("members",)

        widgets = {
             "members": forms.CheckboxSelectMultiple(),
        }