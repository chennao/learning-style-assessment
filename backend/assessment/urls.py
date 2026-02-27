from django.urls import path

from assessment.views import health, questions, submit

urlpatterns = [
    path("health", health, name="health"),
    path("questions", questions, name="questions"),
    path("submit", submit, name="submit"),
]
