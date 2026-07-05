import platform

import psutil


def _bytes_to_gb(value: int) -> float:
    return round(value / (1024**3), 2)


def get_system_info() -> dict:
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    return {
        "OS": platform.platform(),
        "CPU Physical Cores": psutil.cpu_count(logical=False),
        "CPU Logical Cores": psutil.cpu_count(logical=True),
        "RAM GB": _bytes_to_gb(memory.total),
        "Disk Total GB": _bytes_to_gb(disk.total),
        "Disk Free GB": _bytes_to_gb(disk.free),
    }
