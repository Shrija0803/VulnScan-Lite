import socket

COMMON_PORTS = [21, 22, 23, 25, 53, 80, 110, 139, 143, 443, 445, 3306, 8080]

def scan_ports(host):
    open_ports = []

    for port in COMMON_PORTS:
        try:
            s = socket.socket()
            s.settimeout(1)
            s.connect((host, port))
            open_ports.append(port)
            s.close()
        except:
            pass

    return open_ports