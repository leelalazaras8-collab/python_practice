ip_addresses = [
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.30"
]

assessment_info = ("python practice","security",
                   "testing")

open_ports = {22, 25, 80 , 443 , 443}

target_ip = {
    "ip" : "192.168.1.10",
    "port" : 443,
    "status" : "active"
}

print("python security analysis ")

print("target ip adresses:")

for ip in ip_addresses:
    print(ip)

print("assessment:",assessment_info[1])

print("unique ports :",open_ports)

for port in open_ports:
    print(port)


print("target information :")

print("ip address:",target_ip["ip"])

print("port no:",target_ip["port"])

print("status:",target_ip["status"])

print("target summary:",target_ip)
new_ip = "192.168.1.40"

ip_addresses.append(new_ip)

print("added a new ip",new_ip)

print("updated no of ip addresses are:",len(ip_addresses))