def check_port():
    port = int(input("enter the port no:"))

    if port == 443:
        return "HTTPS service port"
    else:
        return "other port"

result = check_port()
print(result)

def check_ip(ip):
    if ip == "192.168.1.10":
        return "ip found"
    else:
        return "ip not found"
print("result:",check_ip("192.168.1.10"))
    