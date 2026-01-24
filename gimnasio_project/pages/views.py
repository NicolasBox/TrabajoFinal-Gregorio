from django.views.generic import ListView, DetailView, DeleteView, UpdateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Page


class PageListView(ListView):
    model = Page
    template_name = "pages/page_list.html"
    context_object_name = "pages"


class PageDetailView(DetailView):
    model = Page
    template_name = "pages/page_detail.html"


class PageUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Page
    fields = ["title", "subtitle", "content", "image"]
    template_name = "pages/page_form.html"

    def test_func(self):
        page = self.get_object()
        return self.request.user == page.author
    
    def get_success_url(self):
        return reverse_lazy("pages:detail", kwargs={"pk": self.object.pk})

class PageDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Page
    template_name = "pages/page_confirm_delete.html"
    success_url = reverse_lazy("pages:list")

    def test_func(self):
        page = self.get_object()
        return self.request.user == page.author
