"""Show basic system information (OS, Python, CPU, disk, memory if available).

Example:
    python system_info.py
"""
import argparse, os, platform, shutil, sys

def gb(n): return f"{n/1024**3:.1f} GB"

def main():
    p=argparse.ArgumentParser(description=__doc__); p.parse_args()
    print(f"OS: {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Python: {sys.version.split()[0]}")
    print(f"CPU cores: {os.cpu_count()}")
    total, used, free = shutil.disk_usage(os.path.expanduser("~"))
    print(f"Disk (home): {gb(used)} used / {gb(total)} total, {gb(free)} free")
    try:
        import psutil
        mem=psutil.virtual_memory()
        print(f"Memory: {gb(mem.used)} used / {gb(mem.total)} total ({mem.percent}%)")
    except ImportError:
        print("Memory: install psutil for memory details (pip install psutil)")

if __name__=="__main__": main()
