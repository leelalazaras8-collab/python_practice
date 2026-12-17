def check_port(port):
    allowed_ports = (443,80)
    if port in allowed_ports:
        return True
    else:
        return False 