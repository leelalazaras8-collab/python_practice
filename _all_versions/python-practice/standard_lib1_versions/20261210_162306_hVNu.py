import platform
from datetime import datetime
from collections import Counter

operating_system = platform.system()
python_version = platform.python_version()

current_time = datetime.now().astimezone
formatted_time = current_time.strftime("%Y-%M-%D %H-%M-%S %Z")

security_events = [
    "success",
    "failed",
    "failed",
    "failed",
    "success",
    "acc blocked"
]

event_counts = Counter(security_events)

print("ENVIRONMENT REPORT")
print("=========================")

print("OPERATING SYSTEM:",operating_system)
print("current time:",current_time)
print("formatted time:",formatted_time)

print("===========================")
print("SECURITY EVENT SUMMARY")

for event , count in event_counts.items():
    print(event,":",count)