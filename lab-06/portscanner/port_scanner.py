from scapy.all import *
import socket

COMMON_PORTS = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3389]

def scan_common_ports(target_domain, timeout=2):
    open_ports = []
    target_ip = socket.gethostbyname(target_domain)
    
    print(f"[*] Quét {target_domain} ({target_ip})...")
    
    for port in COMMON_PORTS:
        try:
            response = sr1(IP(dst=target_ip)/TCP(dport=port, flags="S"), 
                          timeout=timeout, verbose=0)
            
            if response and response.haslayer(TCP) and response[TCP].flags == 0x12:
                open_ports.append(port)
                print(f"[+] Port {port}: OPEN")
                send(IP(dst=target_ip)/TCP(dport=port, flags="R"), verbose=0)
            else:
                print(f"[-] Port {port}: CLOSED")
                
        except Exception as e:
            print(f"[!] Error scanning port {port}: {e}")
    
    return open_ports

def main():
    target_domain = input("Enter the target domain: ")
    open_ports = scan_common_ports(target_domain)
    
    if open_ports:
        print("\n=== KẾT QUẢ ===")
        print(f"Các cổng mở: {open_ports}")
        print(f"Tổng số cổng mở: {len(open_ports)}")
    else:
        print("\n[!] Không tìm thấy cổng mở nào.")

if __name__ == "__main__":
    main()