from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("signup/", views.signup, name="signup"),
    path("login/", auth_views.LoginView.as_view(), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("create/", views.create_resume, name="create_resume"),
    path("resume/<int:pk>/", views.resume_detail, name="resume_detail"),
    path("resume/<int:pk>/download/", views.download_pdf, name="download_pdf"),
    #path("resume/<int:resume_id>/pdf/", views.resume_pdf, name="resume_pdf"),

]
