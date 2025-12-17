from django import forms
from .models import *

class SchoolForm(forms.ModelForm):
    class Meta:
        model = School
        fields = '__all__'

class AnnouncementForm(forms.ModelForm):
    class Meta:
        model = Announcement
        fields = '__all__'

class ClassUpdateForm(forms.ModelForm):
    class Meta:
        model = ClassUpdate
        fields = '__all__'

class SchoolCalendarEventForm(forms.ModelForm):
    class Meta:
        model = SchoolCalendarEvent
        fields = '__all__'
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'end_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }

class FeeReminderForm(forms.ModelForm):
    class Meta:
        model = FeeReminder
        fields = '__all__'

class NotificationForm(forms.ModelForm):
    class Meta:
        model = Notification
        fields = '__all__'
