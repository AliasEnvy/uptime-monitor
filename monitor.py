import requests
import time
from datetime import datetime

def check_site(url):
    try:
        r = requests.get(url, timeout=5)
        return r.status_code == 200
    except:
        return False

def main():
    with open('sites.txt', 'r') as f:
        sites = [line.strip() for line in f if line.strip()]
    
    print(f"Monitoring {len(sites)} sites\n")
    
    while True:
        for site in sites:
            status = check_site(site)
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            if status:
                print(f"[{timestamp}] {site} - UP")
            else:
                print(f"[{timestamp}] {site} - DOWN")
                with open('downtime.log', 'a') as f:
                    f.write(f"{timestamp} - {site} DOWN\n")
        
        print()
        time.sleep(60)

if __name__ == "__main__":
    main()
