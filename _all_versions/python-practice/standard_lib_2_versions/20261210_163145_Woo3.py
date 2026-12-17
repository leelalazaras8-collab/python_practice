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

