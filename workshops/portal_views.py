from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .forms import ProfilePhotoForm, WorkshopForm
from .models import UserProfile, Workshop


@login_required(login_url="workshops:login")
@require_http_methods(["GET", "POST"])
def workshop_form(request, pk=None):
    workshop = None
    if pk is not None:
        workshop = get_object_or_404(Workshop, pk=pk, created_by=request.user)

    if request.method == "POST":
        form = WorkshopForm(request.POST, instance=workshop)
        if form.is_valid():
            record = form.save(commit=False)
            record.created_by = request.user
            record.save()
            return redirect("workshops:detail", pk=record.pk)
    else:
        form = WorkshopForm(instance=workshop)

    heading = "Edit workshop" if workshop else "Propose workshop"
    return render(request, "workshops/workshop_form.html", {
        "form": form, "heading": heading,
    })


@login_required(login_url="workshops:login")
@require_http_methods(["GET", "POST"])
def workshop_delete(request, pk):
    workshop = get_object_or_404(Workshop, pk=pk, created_by=request.user)
    if request.method == "POST":
        workshop.delete()
        return redirect("workshops:list")
    return render(request, "workshops/confirm_delete.html", {"workshop": workshop})


@login_required(login_url="workshops:login")
@require_http_methods(["GET", "POST"])
def profile(request):
    profile_record = UserProfile.objects.filter(user=request.user).first()
    if profile_record is None:
        profile_record = UserProfile(user=request.user)

    if request.method == "POST":
        form = ProfilePhotoForm(request.POST, request.FILES, instance=profile_record)
        if form.is_valid():
            form.save()
            return redirect("workshops:profile")
    else:
        form = ProfilePhotoForm(instance=profile_record)

    return render(request, "workshops/profile.html", {
        "form": form, "profile_record": profile_record,
    })
