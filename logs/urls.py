from django.urls import path 
from .import views

urlpatterns = [
    path("requests", views.create_request),
    path("requests/list", views.list_requests),
    path("requests/average", views.average_response_time),
]
