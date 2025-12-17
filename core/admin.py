from django.contrib import admin
from .models import School, User, Announcement, ClassUpdate, SchoolCalendarEvent, FeeReminder, Notification, AuditLog

@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'contact_email', 'is_active', 'created_at')

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'role', 'school', 'is_active')

admin.site.register(Announcement)
admin.site.register(ClassUpdate)
admin.site.register(SchoolCalendarEvent)
admin.site.register(FeeReminder)
admin.site.register(Notification)
admin.site.register(AuditLog)
