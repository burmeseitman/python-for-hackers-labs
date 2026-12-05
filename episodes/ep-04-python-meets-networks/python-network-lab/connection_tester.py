import socket

target_ip = "127.0.0.1"
target_port = 8000

client = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

client.settimeout(3)

try:
    result = client.connect_ex(
        (target_ip, target_port)
    )

    if result == 0:
        print(
            f"[+] Connection Successful: "
            f"{target_ip}:{target_port}"
        )
    else:
        print(
            f"[-] Connection Failed: "
            f"{target_ip}:{target_port}"
        )

except socket.timeout:
    print("[!] Connection Timed Out")

except OSError as error:
    print(f"[!] Network Error: {error}")

finally:
    client.close()