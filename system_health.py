import psutil
import tkinter as tk
from tkinter import ttk

def update_stats():
    # CPU
    cpu_usage = psutil.cpu_percent(interval=1)
    cpu_label.config(text=f"CPU Usage: {cpu_usage}%")
    cpu_bar['value'] = cpu_usage

    # Memory
    memory = psutil.virtual_memory()
    mem_usage = memory.percent
    mem_label.config(text=f"Memory Usage: {mem_usage}% ({round(memory.used/1e9,2)}GB/{round(memory.total/1e9,2)}GB)")
    mem_bar['value'] = mem_usage

    # Disk
    disk = psutil.disk_usage('/')
    disk_usage = disk.percent
    disk_label.config(text=f"Disk Usage: {disk_usage}% ({round(disk.used/1e9,2)}GB/{round(disk.total/1e9,2)}GB)")
    disk_bar['value'] = disk_usage

    # Refresh every 2000 ms (2 sec)
    root.after(2000, update_stats)

# GUI Setup
root = tk.Tk()
root.title("System Health Monitor")
root.geometry("500x500")

# CPU
cpu_label = tk.Label(root, text="CPU Usage: ", font=("Arial", 12))
cpu_label.pack(pady=5)
cpu_bar = ttk.Progressbar(root, length=300, maximum=100)
cpu_bar.pack(pady=5)

# Memory
mem_label = tk.Label(root, text="Memory Usage: ", font=("Arial", 12))
mem_label.pack(pady=5)
mem_bar = ttk.Progressbar(root, length=300, maximum=100)
mem_bar.pack(pady=5)

# Disk
disk_label = tk.Label(root, text="Disk Usage: ", font=("Arial", 12))
disk_label.pack(pady=5)
disk_bar = ttk.Progressbar(root, length=300, maximum=100)
disk_bar.pack(pady=5)

# Start updating
update_stats()

root.mainloop()
