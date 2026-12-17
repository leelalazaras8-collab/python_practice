import platform
from datetime import datetime
from collections import Counter

system = platform.system()
version = platform.version()
now = datetime.now()

events = [
    "success",
    "failed",
    "success",
    "failed",
    "success"
]

print("system fundamentals")
print("=======================")

print("system:",system)
print("version",version)
print("date:",now)

counts = Counter(events)
print(counts.most_common())
