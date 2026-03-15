from django.db import models


class Snapshot(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)

    cpu_percent = models.FloatField(null=True, blank=True)
    cpu_cores_logical = models.IntegerField(null=True, blank=True)
    cpu_cores_physical = models.IntegerField(null=True, blank=True)

    memory_total_gb = models.FloatField(null=True, blank=True)
    memory_used_gb = models.FloatField(null=True, blank=True)
    memory_available_gb = models.FloatField(null=True, blank=True)
    memory_percent = models.FloatField(null=True, blank=True)

    disk_total_gb = models.FloatField(null=True, blank=True)
    disk_used_gb = models.FloatField(null=True, blank=True)
    disk_free_gb = models.FloatField(null=True, blank=True)
    disk_percent = models.FloatField(null=True, blank=True)

    system_platform = models.CharField(max_length=128, blank=True, default='')
    system_platform_release = models.CharField(max_length=128, blank=True, default='')
    system_platform_version = models.CharField(max_length=128, blank=True, default='')
    system_machine = models.CharField(max_length=128, blank=True, default='')
    system_processor = models.CharField(max_length=256, blank=True, default='')

    def __str__(self):
        return f"Snapshot {self.created_at:%Y-%m-%d %H:%M:%S}"
