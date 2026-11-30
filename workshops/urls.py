from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

app_name = "workshops"

urlpatterns = [
    path("", views.workshop_list, name="list"),
    path("signup/", views.signup, name="signup"),
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="workshops/login.html",
            next_page="workshops:list",
        ),
        name="login",
    ),
    path(
        "logout/",
        auth_views.LogoutView.as_view(next_page="workshops:list"),
        name="logout",
    ),
    path("workshops/<int:pk>/", views.workshop_detail, name="detail"),
]

from . import portal_views

urlpatterns += [
    path("propose/", portal_views.workshop_form, name="propose"),
    path("workshops/<int:pk>/edit/", portal_views.workshop_form, name="edit"),
    path("workshops/<int:pk>/delete/", portal_views.workshop_delete, name="delete"),
    path("profile/", portal_views.profile, name="profile"),
]
