
import psutil

# Set usage threshold
THRESHOLD = 80

print("===== SYSTEM HEALTH MONITORING =====")

# Check CPU usage
cpu_usage = psutil.cpu_percent(interval=1)
print("CPU Usage:", cpu_usage, "%")

if cpu_usage > THRESHOLD:
    print("ALERT: High CPU Usage!")
else:
    print("CPU Status: Normal")

# Check Memory usage
memory = psutil.virtual_memory()
memory_usage = memory.percent

print("Memory Usage:", memory_usage, "%")

if memory_usage > THRESHOLD:
    print("ALERT: High Memory Usage!")
else:
    print("Memory Status: Normal")

# Check Disk usage
disk = psutil.disk_usage('/')
disk_usage = disk.percent

print("Disk Usage:", disk_usage, "%")

if disk_usage > THRESHOLD:
    print("ALERT: Low Disk Space!")
else:
    print("Disk Status: Normal")

# Check running processes
process_count = len(psutil.pids())
print("Running Processes:", process_count)

print("===== MONITORING COMPLETED =====")
