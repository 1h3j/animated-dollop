from django.contrib import admin
from .models import RFIDTag, Webhook, LogEntry

@admin.register(RFIDTag)
class RFIDTagAdmin(admin.ModelAdmin):
    list_display = ('tag_id', 'name')

@admin.register(Webhook)
class WebhookAdmin(admin.ModelAdmin):
    list_display = ('url',)

@admin.register(LogEntry)
class LogEntryAdmin(admin.ModelAdmin):
    list_display = ('timestamp', 'message', 'tag', 'webhook_used')
    readonly_fields = ('timestamp',)
