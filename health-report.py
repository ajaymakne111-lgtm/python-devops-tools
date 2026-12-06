import psutil

print("CPU:")
print(psutil.cpu_percent())

print("Memory:")
print(psutil.virtual_memory())

print("Disk:")
print(psutil.disk_usage('/'))
