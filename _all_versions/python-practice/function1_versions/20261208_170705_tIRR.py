def check_port():
    port = int(input("enter the port no:"))

    if port == 443:
        return "HTTPS service port"
    else:
        return "other port"

    result = check_port()
    print(result)
    