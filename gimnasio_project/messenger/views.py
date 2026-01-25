from django.views.generic import ListView, CreateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Message
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404


class InboxView(LoginRequiredMixin, ListView):
    model = Message
    template_name = "messenger/inbox.html"
    context_object_name = "messages"

    def get_queryset(self):
        return Message.objects.filter(receiver=self.request.user).order_by("-created_at")


class MessageCreateView(LoginRequiredMixin, CreateView):
    model = Message
    fields = ["receiver", "content"]
    template_name = "messenger/message_form.html"
    success_url = reverse_lazy("messenger:inbox")

    def form_valid(self, form):
        form.instance.sender = self.request.user
        return super().form_valid(form)

class MessageDetailView(LoginRequiredMixin, DetailView):
    model = Message
    template_name = "messenger/message_detail.html"
    context_object_name = "message"

    def get_object(self):
        message = get_object_or_404(
            Message,
            pk=self.kwargs["pk"],
            receiver=self.request.user
        )
        message.is_read = True
        message.save()
        return message