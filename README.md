# PyNet-Scanner

A lightweight, multi-threaded network reconnaissance tool written in Python. It efficiently identifies active hosts on a local subnet and checks for common open ports.

## Features
* **ICMP Checking:** Uses ping requests to verify host availability.
* **Multi-threading:** Utilizes `ThreadPoolExecutor` for high-speed concurrent scanning.
* **Port Discovery:** Automatically scans for common service ports (22, 80, 443).
* **Lightweight:** No heavy external dependencies required.

## How It Works
The script iterates through a defined range of IP addresses within a subnet. For each IP, it:
1.  Sends a single ICMP echo request (Ping).
2.  If the host responds, it attempts to establish a socket connection on specific ports to determine if services are reachable.

## Prerequisites
* Python 3.x
* Admin/Root privileges (sometimes required for ICMP/Ping operations depending on OS settings).

## Technical Note
The current implementation uses the Windows-specific ping flag `-n`. For Linux or macOS compatibility, the command should be modified to use the `-c` flag:
* **Windows:** `["ping", "-n", "1", ip]`
* **Linux/macOS:** `["ping", "-c", "1", ip]`
