from django.db import models


class RequestLog(models.Model):
    user = models.CharField(max_length=225)
    endpoint = models.CharField(max_length=225)
    response_time = models.FloatField(help_text="Time in milliseconds")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

        def __str__(self):
            return f"{self.user} {self.endpoint}"
