import socket
import subprocess
from concurrent.futures import ThreadPoolExecutor


def ping(ip):
    try:
        subprocess.check_output(
            ["ping", "-n", "1", ip],
            stderr=subprocess.DEVNULL
        )
        return True
    except:
        return False


def scan_host(ip):
    print(f"Scanning {ip}...")  # DEBUG

    if ping(ip):
        print(f"[+] Host aktív: {ip}")
        for port in [22, 80, 443]:
            try:
                sock = socket.socket()
                sock.settimeout(1)
                sock.connect((ip, port))
                print(f"    [OPEN] Port {port}")
            except:
                pass


def main():
    base_ip = "192.168.1."  

    with ThreadPoolExecutor(max_workers=20) as executor:
        for i in range(1, 10):
            ip = base_ip + str(i)
            executor.submit(scan_host, ip)


if __name__ == "__main__":
    main()