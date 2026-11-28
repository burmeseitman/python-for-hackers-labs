filename = "system.log"
ip_address = "192.168.1.10"
port = 443
is_suspicious = True

print(filename)
print(ip_address)
print(port)
print(is_suspicious)

failed_attempts = 5

if failed_attempts >= 5:
    print("Warning: Too many failed login attempts")
else:
    print("Login activity is normal")

files = ["config.txt", "server.log", "database.db"]

for filename in files:
    print("Checking:", filename)

def check_port(port):
    if port == 443:
        return "HTTPS"
    elif port == 80:
        return "HTTP"
    else:
        return "Unknown Service"

print(check_port(443))
