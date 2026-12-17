def check_port(port):
    if port in (443,80):
        return True
    else:
        return False 