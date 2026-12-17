user_role = "analyst"
is_authorized = True

if is_authorized:
    if user_role == "admin":
        print("admin access")
    elif user_role == "analyst":
        print("Analyst access") 
    else:
        print("Access granted")
else:
    print("Access denied")
                   