

from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.DashboardView.as_view(), name='dashboard'),
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('schools/', views.SchoolListView.as_view(), name='school_list'),
    path('schools/add/', views.SchoolCreateView.as_view(), name='school_add'),
    path('schools/<int:pk>/edit/', views.SchoolUpdateView.as_view(), name='school_edit'),
    path('schools/<int:pk>/delete/', views.SchoolDeleteView.as_view(), name='school_delete'),
    path('users/', views.UserListView.as_view(), name='user_list'),
    path('users/add/', views.UserCreateView.as_view(), name='user_add'),
    path('users/<int:pk>/edit/', views.UserUpdateView.as_view(), name='user_edit'),
    path('users/<int:pk>/delete/', views.UserDeleteView.as_view(), name='user_delete'),
    path('announcements/', views.AnnouncementListView.as_view(), name='announcement_list'),
    path('announcements/add/', views.AnnouncementCreateView.as_view(), name='announcement_add'),
    path('announcements/<int:pk>/edit/', views.AnnouncementUpdateView.as_view(), name='announcement_edit'),
    path('announcements/<int:pk>/delete/', views.AnnouncementDeleteView.as_view(), name='announcement_delete'),
    path('classupdates/', views.ClassUpdateListView.as_view(), name='classupdate_list'),
    path('classupdates/add/', views.ClassUpdateCreateView.as_view(), name='classupdate_add'),
    path('classupdates/<int:pk>/edit/', views.ClassUpdateUpdateView.as_view(), name='classupdate_edit'),
    path('classupdates/<int:pk>/delete/', views.ClassUpdateDeleteView.as_view(), name='classupdate_delete'),
    path('calendarevents/', views.SchoolCalendarEventListView.as_view(), name='calendarevent_list'),
    path('calendarevents/add/', views.SchoolCalendarEventCreateView.as_view(), name='calendarevent_add'),
    path('calendarevents/<int:pk>/edit/', views.SchoolCalendarEventUpdateView.as_view(), name='calendarevent_edit'),
    path('calendarevents/<int:pk>/delete/', views.SchoolCalendarEventDeleteView.as_view(), name='calendarevent_delete'),
    path('feereminders/', views.FeeReminderListView.as_view(), name='feereminder_list'),
    path('feereminders/add/', views.FeeReminderCreateView.as_view(), name='feereminder_add'),
    path('feereminders/<int:pk>/edit/', views.FeeReminderUpdateView.as_view(), name='feereminder_edit'),
    path('feereminders/<int:pk>/delete/', views.FeeReminderDeleteView.as_view(), name='feereminder_delete'),
    path('notifications/', views.NotificationListView.as_view(), name='notification_list'),
    path('notifications/add/', views.NotificationCreateView.as_view(), name='notification_add'),
    path('notifications/<int:pk>/edit/', views.NotificationUpdateView.as_view(), name='notification_edit'),
    path('notifications/<int:pk>/delete/', views.NotificationDeleteView.as_view(), name='notification_delete'),
    path('auditlogs/', views.AuditLogListView.as_view(), name='auditlog_list'),
    path('notifications/unread/', views.unread_notifications, name='notifications_unread'),
    path('notifications/mark-read/<int:pk>/', views.mark_notification_read, name='notification_mark_read'),
    # Add CRUD URLs for all models here
]
