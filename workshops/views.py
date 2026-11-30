from django.core.paginator import Paginator
from django.shortcuts import render
from django.utils import timezone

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