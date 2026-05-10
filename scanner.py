import socket
import datetime
import threading

print("="*40)
print("Port Scanner Tool")
print("Created by: RITIK SINGH")
print(datetime.datetime.now().date())
print("="*40)

host = input("Enter that ip address which is you want to scan: ")
while True:
    try:
        start_ports = int(input("Enter the starting number ports: "))
        end_ports = int(input("Enter the ending number of ports: "))

        if (start_ports >= 0 and end_ports <= 65535) and start_ports <= end_ports:
            break
        else:
            print("error")
    except:
        print("Please enter valid port only!")

lock = threading.Lock()
counter = 0

def scan_port(host, port):
    global counter

    socket_object = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket_object.settimeout(1)

    result = socket_object.connect_ex((host, port))
    service = {20: "FTP",
                22: "SSH, [TCP]",
                23: "Telnet, [TCP]",
                25: "SMTP, [TCP]",
                53: "DNS, [UDP]",
                69: "TFTP, [UDP]",
                80: "HTTP, [TCP]",
                110: "POP3, [TCP]",
                143: "IMAP4, [TCP]",
                443: "HTTPS, [TCP]"}
    if result == 0: 
        with lock:
            counter += 1
        service = service.get(port, "unknown")
        print(f"port {port} is open --> {service}")
    socket_object.close()
        
print(f"Scan started at: {datetime.datetime.now()}")

thread = []

for port in range(start_ports, end_ports + 1):
    t = threading.Thread(target = scan_port, args = (host, port))
    t.start()
    thread.append(t)
for t in thread:
    t.join()

print(counter)

print(f"Scan ended at: {datetime.datetime.now()}")
