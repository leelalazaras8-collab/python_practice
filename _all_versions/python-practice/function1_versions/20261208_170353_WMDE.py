def check_port(port):
    port = input("enter the port no:",port)

    if port == 443:
        return "HTTPS service port"
    else:
        return "other port"
    