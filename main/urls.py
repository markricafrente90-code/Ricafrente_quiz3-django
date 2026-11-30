from django.urls import path
from . import views

urlpatterns = [
    path("", views.student_profiles, name="student_profiles"),
    path("student/<int:student_id>/", views.student_profiles, name="student_profile_detail"),
]