# Add this at the end of the file
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponseForbidden
from django.contrib.auth.decorators import login_required

@csrf_exempt
@login_required
def mark_notification_read(request, pk):
    if request.method == 'POST':
        try:
            notification = Notification.objects.get(pk=pk, user=request.user)
        except Notification.DoesNotExist:
            return HttpResponseForbidden()
        notification.is_read = True
        notification.save()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'error': 'Invalid request'}, status=400)
from .models import *
from .forms import *

from django.http import JsonResponse, HttpResponseForbidden
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views.generic import DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required

# Notification Polling (JSON endpoint)
@login_required
def unread_notifications(request):
    notifications = Notification.objects.filter(user=request.user, is_read=False).order_by('-created_at')
    data = [
        {
            'id': n.id,
            'message': n.message,
            'created_at': n.created_at.strftime('%Y-%m-%d %H:%M'),
        }
        for n in notifications
    ]
    return JsonResponse({'unread': data, 'count': notifications.count()})

# Mark notification as read
@method_decorator(csrf_exempt, name='dispatch')
class MarkNotificationReadView(LoginRequiredMixin, DeleteView):
    model = Notification
    http_method_names = ['post']

    def post(self, request, *args, **kwargs):
        notification = self.get_object()
        if notification.user != request.user:
            return HttpResponseForbidden()
        notification.is_read = True
        notification.save()
        return JsonResponse({'success': True})
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import *
from .forms import *

class RoleRequiredMixin(UserPassesTestMixin):
    allowed_roles = []
    def test_func(self):
        return self.request.user.role in self.allowed_roles

# AuditLog List/Export View
from django.http import HttpResponse
import csv

class AuditLogListView(LoginRequiredMixin, RoleRequiredMixin, ListView):
    model = AuditLog
    template_name = 'core/auditlog/list.html'
    allowed_roles = ['super_admin', 'admin']

    def get(self, request, *args, **kwargs):
        if 'export' in request.GET:
            return self.export_csv()
        return super().get(request, *args, **kwargs)

    def export_csv(self):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="auditlog.csv"'
        writer = csv.writer(response)
        writer.writerow(['User', 'Action', 'Model', 'Timestamp', 'IP Address'])
        for log in AuditLog.objects.all():
            writer.writerow([
                log.user,
                log.action,
                log.model_name,
                log.timestamp,
                log.ip_address
            ])
        return response

# Notification CRUD Views
class NotificationListView(LoginRequiredMixin, RoleRequiredMixin, ListView):
    model = Notification
    template_name = 'core/notification/list.html'
    allowed_roles = ['super_admin', 'admin', 'teacher', 'parent']

class NotificationCreateView(LoginRequiredMixin, RoleRequiredMixin, CreateView):
    model = Notification
    form_class = NotificationForm
    template_name = 'core/notification/form.html'
    success_url = reverse_lazy('notification_list')
    allowed_roles = ['super_admin', 'admin', 'teacher']

class NotificationUpdateView(LoginRequiredMixin, RoleRequiredMixin, UpdateView):
    model = Notification
    form_class = NotificationForm
    template_name = 'core/notification/form.html'
    success_url = reverse_lazy('notification_list')
    allowed_roles = ['super_admin', 'admin', 'teacher']

class NotificationDeleteView(LoginRequiredMixin, RoleRequiredMixin, DeleteView):
    model = Notification
    template_name = 'core/notification/confirm_delete.html'
    success_url = reverse_lazy('notification_list')
    allowed_roles = ['super_admin', 'admin', 'teacher']

# FeeReminder CRUD Views
class FeeReminderListView(LoginRequiredMixin, RoleRequiredMixin, ListView):
    model = FeeReminder
    template_name = 'core/feereminder/list.html'
    allowed_roles = ['super_admin', 'admin']

class FeeReminderCreateView(LoginRequiredMixin, RoleRequiredMixin, CreateView):
    model = FeeReminder
    form_class = FeeReminderForm
    template_name = 'core/feereminder/form.html'
    success_url = reverse_lazy('feereminder_list')
    allowed_roles = ['super_admin', 'admin']

class FeeReminderUpdateView(LoginRequiredMixin, RoleRequiredMixin, UpdateView):
    model = FeeReminder
    form_class = FeeReminderForm
    template_name = 'core/feereminder/form.html'
    success_url = reverse_lazy('feereminder_list')
    allowed_roles = ['super_admin', 'admin']

class FeeReminderDeleteView(LoginRequiredMixin, RoleRequiredMixin, DeleteView):
    model = FeeReminder
    template_name = 'core/feereminder/confirm_delete.html'
    success_url = reverse_lazy('feereminder_list')
    allowed_roles = ['super_admin', 'admin']

# SchoolCalendarEvent CRUD Views
class SchoolCalendarEventListView(LoginRequiredMixin, RoleRequiredMixin, ListView):
    model = SchoolCalendarEvent
    template_name = 'core/calendarevent/list.html'
    allowed_roles = ['super_admin', 'admin']

class SchoolCalendarEventCreateView(LoginRequiredMixin, RoleRequiredMixin, CreateView):
    model = SchoolCalendarEvent
    form_class = SchoolCalendarEventForm
    template_name = 'core/calendarevent/form.html'
    success_url = reverse_lazy('calendarevent_list')
    allowed_roles = ['super_admin', 'admin']

class SchoolCalendarEventUpdateView(LoginRequiredMixin, RoleRequiredMixin, UpdateView):
    model = SchoolCalendarEvent
    form_class = SchoolCalendarEventForm
    template_name = 'core/calendarevent/form.html'
    success_url = reverse_lazy('calendarevent_list')
    allowed_roles = ['super_admin', 'admin']

class SchoolCalendarEventDeleteView(LoginRequiredMixin, RoleRequiredMixin, DeleteView):
    model = SchoolCalendarEvent
    template_name = 'core/calendarevent/confirm_delete.html'
    success_url = reverse_lazy('calendarevent_list')
    allowed_roles = ['super_admin', 'admin']

# ClassUpdate CRUD Views
class ClassUpdateListView(LoginRequiredMixin, RoleRequiredMixin, ListView):
    model = ClassUpdate
    template_name = 'core/classupdate/list.html'
    allowed_roles = ['super_admin', 'admin', 'teacher']

class ClassUpdateCreateView(LoginRequiredMixin, RoleRequiredMixin, CreateView):
    model = ClassUpdate
    form_class = ClassUpdateForm
    template_name = 'core/classupdate/form.html'
    success_url = reverse_lazy('classupdate_list')
    allowed_roles = ['super_admin', 'admin', 'teacher']

class ClassUpdateUpdateView(LoginRequiredMixin, RoleRequiredMixin, UpdateView):
    model = ClassUpdate
    form_class = ClassUpdateForm
    template_name = 'core/classupdate/form.html'
    success_url = reverse_lazy('classupdate_list')
    allowed_roles = ['super_admin', 'admin', 'teacher']

class ClassUpdateDeleteView(LoginRequiredMixin, RoleRequiredMixin, DeleteView):
    model = ClassUpdate
    template_name = 'core/classupdate/confirm_delete.html'
    success_url = reverse_lazy('classupdate_list')
    allowed_roles = ['super_admin', 'admin', 'teacher']

# Announcement CRUD Views
class AnnouncementListView(LoginRequiredMixin, RoleRequiredMixin, ListView):
    model = Announcement
    template_name = 'core/announcement/list.html'
    allowed_roles = ['super_admin', 'admin']

class AnnouncementCreateView(LoginRequiredMixin, RoleRequiredMixin, CreateView):
    model = Announcement
    form_class = AnnouncementForm
    template_name = 'core/announcement/form.html'
    success_url = reverse_lazy('announcement_list')
    allowed_roles = ['super_admin', 'admin']

class AnnouncementUpdateView(LoginRequiredMixin, RoleRequiredMixin, UpdateView):
    model = Announcement
    form_class = AnnouncementForm
    template_name = 'core/announcement/form.html'
    success_url = reverse_lazy('announcement_list')
    allowed_roles = ['super_admin', 'admin']

class AnnouncementDeleteView(LoginRequiredMixin, RoleRequiredMixin, DeleteView):
    model = Announcement
    template_name = 'core/announcement/confirm_delete.html'
    success_url = reverse_lazy('announcement_list')
    allowed_roles = ['super_admin', 'admin']

class RoleRequiredMixin(UserPassesTestMixin):
    allowed_roles = []
    def test_func(self):
        return self.request.user.role in self.allowed_roles


class SchoolListView(LoginRequiredMixin, RoleRequiredMixin, ListView):
    model = School
    template_name = 'core/school/list.html'
    allowed_roles = ['super_admin']

class SchoolCreateView(LoginRequiredMixin, RoleRequiredMixin, CreateView):
    model = School
    form_class = SchoolForm
    template_name = 'core/school/form.html'
    success_url = reverse_lazy('school_list')
    allowed_roles = ['super_admin']

class SchoolUpdateView(LoginRequiredMixin, RoleRequiredMixin, UpdateView):
    model = School
    form_class = SchoolForm
    template_name = 'core/school/form.html'
    success_url = reverse_lazy('school_list')
    allowed_roles = ['super_admin']

class SchoolDeleteView(LoginRequiredMixin, RoleRequiredMixin, DeleteView):
    model = School
    template_name = 'core/school/confirm_delete.html'
    success_url = reverse_lazy('school_list')
    allowed_roles = ['super_admin']


# User CRUD Views (excluding superuser management)
class UserListView(LoginRequiredMixin, RoleRequiredMixin, ListView):
    model = User
    template_name = 'core/user/list.html'
    allowed_roles = ['super_admin', 'admin']
    queryset = User.objects.exclude(is_superuser=True)

class UserCreateView(LoginRequiredMixin, RoleRequiredMixin, CreateView):
    model = User
    form_class = forms.modelform_factory(User, exclude=['last_login', 'date_joined', 'is_superuser', 'user_permissions', 'groups', 'password'])
    template_name = 'core/user/form.html'
    success_url = reverse_lazy('user_list')
    allowed_roles = ['super_admin', 'admin']

class UserUpdateView(LoginRequiredMixin, RoleRequiredMixin, UpdateView):
    model = User
    form_class = forms.modelform_factory(User, exclude=['last_login', 'date_joined', 'is_superuser', 'user_permissions', 'groups', 'password'])
    template_name = 'core/user/form.html'
    success_url = reverse_lazy('user_list')
    allowed_roles = ['super_admin', 'admin']

class UserDeleteView(LoginRequiredMixin, RoleRequiredMixin, DeleteView):
    model = User
    template_name = 'core/user/confirm_delete.html'
    success_url = reverse_lazy('user_list')
    allowed_roles = ['super_admin', 'admin']

class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'core/dashboard.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Add school/user-specific data
        return context
