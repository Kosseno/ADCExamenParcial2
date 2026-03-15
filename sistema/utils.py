import os
import platform

try:
    import psutil
except ImportError:
    psutil = None


def safe_call(func, default=None):
    if psutil is None:
        return default
    try:
        return func()
    except Exception:
        return default


def get_cpu_usage_percent(interval: float = 0.1) -> float | None:
    return safe_call(lambda: psutil.cpu_percent(interval=interval))


def get_memory_info() -> dict[str, float | None]:
    mem = safe_call(psutil.virtual_memory)
    if not mem:
        return {"total_gb": None, "used_gb": None, "available_gb": None, "percent": None}
    return {
        "total_gb": round(mem.total / 1024**3, 2),
        "used_gb": round(mem.used / 1024**3, 2),
        "available_gb": round(mem.available / 1024**3, 2),
        "percent": round(mem.percent, 1),
    }


def get_disk_info(path: str | None = None) -> dict[str, float | None]:
    if path is None:
        path = os.path.abspath(os.sep)
    usage = safe_call(lambda: psutil.disk_usage(path))
    if not usage:
        return {"total_gb": None, "used_gb": None, "free_gb": None, "percent": None}
    return {
        "total_gb": round(usage.total / 1024**3, 2),
        "used_gb": round(usage.used / 1024**3, 2),
        "free_gb": round(usage.free / 1024**3, 2),
        "percent": round(usage.percent, 1),
    }


def get_system_info() -> dict[str, str | int | None]:
    return {
        "platform": platform.system(),
        "platform_version": platform.version(),
        "platform_release": platform.release(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "cpu_cores_logical": safe_call(psutil.cpu_count, None),
        "cpu_cores_physical": safe_call(lambda: psutil.cpu_count(logical=False), None),
    }
