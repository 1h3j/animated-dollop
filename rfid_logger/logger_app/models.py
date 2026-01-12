from django.db import models

class RFIDTag(models.Model):
    tag_id = models.CharField(max_length=50, unique=True, help_text="RFID tag bytes, e.g., AB:CD:EF:12")
    name = models.CharField(max_length=100, help_text="Associated name")

    def __str__(self):
        return f"{self.tag_id} - {self.name}"

class Webhook(models.Model):
    url = models.URLField(help_text="Discord webhook URL")

    def __str__(self):
        return self.url

class LogEntry(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    message = models.TextField()
    tag = models.ForeignKey(RFIDTag, on_delete=models.SET_NULL, null=True, blank=True)
    webhook_used = models.ForeignKey(Webhook, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.timestamp} - {self.message}"
