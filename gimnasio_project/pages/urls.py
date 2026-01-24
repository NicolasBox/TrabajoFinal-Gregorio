from django.urls import path
from .views import PageListView, PageDetailView,  PageDeleteView, PageUpdateView

app_name = "pages"

urlpatterns = [
    path("", PageListView.as_view(), name="list"),
    path("<int:pk>/", PageDetailView.as_view(), name="detail"),
    path("<int:pk>/edit/", PageUpdateView.as_view(), name="edit"),
    path("<int:pk>/delete/", PageDeleteView.as_view(), name="delete"),
]



