from datetime import datetime

from django.shortcuts import redirect, render

from .models import Snapshot
from .utils import get_cpu_usage_percent, get_disk_info, get_memory_info, get_system_info


def system_status(request):
    context = {
        "cpu": {"percent": get_cpu_usage_percent()},
        "memory": get_memory_info(),
        "disk": get_disk_info(),
        "system": get_system_info(),
        "now": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    return render(request, "sistema/system_status.html", context)


def save_snapshot(request):
    cpu = get_cpu_usage_percent()
    memory = get_memory_info()
    disk = get_disk_info()
    system = get_system_info()

    Snapshot.objects.create(
        cpu_percent=cpu,
        cpu_cores_logical=system.get("cpu_cores_logical"),
        cpu_cores_physical=system.get("cpu_cores_physical"),
        memory_total_gb=memory.get("total_gb"),
        memory_used_gb=memory.get("used_gb"),
        memory_available_gb=memory.get("available_gb"),
        memory_percent=memory.get("percent"),
        disk_total_gb=disk.get("total_gb"),
        disk_used_gb=disk.get("used_gb"),
        disk_free_gb=disk.get("free_gb"),
        disk_percent=disk.get("percent"),
        system_platform=system.get("platform"),
        system_platform_release=system.get("platform_release"),
        system_platform_version=system.get("platform_version"),
        system_machine=system.get("machine"),
        system_processor=system.get("processor"),
    )

    return redirect("system_status")


def snapshot_list(request):
    snapshots = Snapshot.objects.order_by("-created_at")[:100]
    return render(request, "sistema/snapshot_list.html", {"snapshots": snapshots})


def integrantes(request):
    return render(request, "sistema/integrantes.html")
