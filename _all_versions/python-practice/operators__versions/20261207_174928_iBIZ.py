port = 443
expected_port = 443

is_authorized = True
is_production_target = False

print("equal ports:",port==expected_port)
print("check whether the port is greater than 80:", port>80)
print("authorized or not:",is_authorized or is_production_target)
print("check whether the port number 443 or 80", port == 443 or port == 80)
pritn("is production target:",not is_production_target)