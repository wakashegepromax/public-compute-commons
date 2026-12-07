"""Check what this machine can run locally."""
import os
import platform
import shutil


def _ram_gb():
    try:
        # Linux / macOS: sysconf is the most portable stdlib option
        pages = os.sysconf("SC_PHYS_PAGES")
        page_size = os.sysconf("SC_PAGE_SIZE")
        return round(pages * page_size / (1024 ** 3), 1)
    except (ValueError, OSError, AttributeError):
        return None


def suggested_model(ram_gb):
    if ram_gb is None:
        return "unknown — check RAM manually, start with a 1B quantized model"
    if ram_gb < 8:
        return "1B quantized model (e.g. Qwen2.5-1.5B / Gemma-3-1B, GGUF Q4)"
    if ram_gb < 16:
        return "3B quantized model (e.g. Qwen2.5-3B / Llama-3.2-3B, GGUF Q4)"
    return "7-8B quantized model (e.g. Qwen2.5-7B / Llama-3.1-8B, GGUF Q4)"


def check():
    ram = _ram_gb()
    total, _used, free = shutil.disk_usage("/")
    return {
        "system": platform.system(),
        "machine": platform.machine(),
        "python": platform.python_version(),
        "cpu_count": os.cpu_count(),
        "ram_gb": ram,
        "disk_free_gb": round(free / (1024 ** 3), 1),
        "disk_total_gb": round(total / (1024 ** 3), 1),
        "suggested_model": suggested_model(ram),
    }
