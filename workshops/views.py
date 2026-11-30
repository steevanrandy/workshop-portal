from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.core.paginator import Paginator
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import ProfilePhotoForm
from .models import Workshop


def workshop_list(request):
    workshops = Workshop.objects.filter(
        session_date__gte=timezone.localdate()
    ).order_by("session_date", "start_time", "pk")

    paginator = Paginator(workshops, 5)
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(
        request,
        "workshops/workshop_list.html",
        {"page_obj": page_obj},
    )


def workshop_detail(request, pk):
    workshop = get_object_or_404(Workshop, pk=pk)
    return render(
        request,
        "workshops/workshop_detail.html",
        {"workshop": workshop},
    )


def signup(request):
    if request.method == "POST":
        account_form = UserCreationForm(request.POST)
        photo_form = ProfilePhotoForm(request.POST, request.FILES)

        account_valid = account_form.is_valid()
        photo_valid = photo_form.is_valid()

        if account_valid and photo_valid:
            with transaction.atomic():
                user = account_form.save()
                profile = photo_form.save(commit=False)
                profile.user = user
                profile.save()

            login(request, user)
            return redirect("workshops:list")
    else:
        account_form = UserCreationForm()
        photo_form = ProfilePhotoForm()

    return render(
        request,
        "workshops/signup.html",
        {"account_form": account_form, "photo_form": photo_form},
    )