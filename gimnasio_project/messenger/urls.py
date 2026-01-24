from django.urls import path
from .views import InboxView, MessageCreateView

app_name = "messenger"

urlpatterns = [
    path("", InboxView.as_view(), name="inbox"),
    path("nuevo/", MessageCreateView.as_view(), name="new"),
]
