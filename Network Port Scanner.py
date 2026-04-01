import socket

def scan_ports(target_ip, ports):
    print(f"Scanning target: {target_ip}\n" + "-"*30)
    for port in ports:
    
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1) 
        
        result = sock.connect_ex((target_ip, port))
        if result == 0:
            print(f"Port {port}:\t OPEN")
        else:
            print(f"Port {port}:\t CLOSED")
        sock.close()

if __name__ == "__main__":
    target = "127.0.0.1" 
    ports_to_scan = [21, 22, 80, 443, 8080]
    scan_ports(target, ports_to_scan)