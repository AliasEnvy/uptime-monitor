import requests
import time
from datetime import datetime
from config import CHECK_INTERVAL, TIMEOUT, SITES_FILE, LOG_FILE

def check_site(url):
    try:
        start = time.time()
        r = requests.get(url, timeout=TIMEOUT)
        elapsed = time.time() - start
        return r.status_code == 200, elapsed
    except:
        return False, 0

def main():
    with open(SITES_FILE, 'r') as f:
        sites = [line.strip() for line in f if line.strip()]
    
    print(f"Monitoring {len(sites)} sites\n")
    
    while True:
        for site in sites:
            status, response_time = check_site(site)
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            if status:
                print(f"[{timestamp}] {site} - UP ({response_time:.2f}s)")
            else:
                print(f"[{timestamp}] {site} - DOWN")
                with open(LOG_FILE, 'a') as f:
                    f.write(f"{timestamp} - {site} DOWN\n")
        
        print()
        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    main()
