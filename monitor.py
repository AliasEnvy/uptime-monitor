#!/usr/bin/env python3
"""
Uptime Monitor - Continuous website and API health checking
"""

import requests
import time
from datetime import datetime
from config import CHECK_INTERVAL, TIMEOUT, SITES_FILE, LOG_FILE, MAX_RESPONSE_TIME


def load_sites():
    """Load URLs from sites file"""
    try:
        with open(SITES_FILE, 'r') as f:
            sites = [line.strip() for line in f if line.strip() and not line.startswith('#')]
        return sites
    except FileNotFoundError:
        print(f"Error: {SITES_FILE} not found")
        print("Create the file and add URLs to monitor (one per line)")
        return []


def check_site(url):
    """Check if a site is up and measure response time"""
    try:
        start_time = time.time()
        response = requests.get(url, timeout=TIMEOUT, allow_redirects=True)
        elapsed = time.time() - start_time
        
        is_up = response.status_code < 400
        
        return {
            'url': url,
            'status': 'UP' if is_up else 'DOWN',
            'status_code': response.status_code,
            'response_time': elapsed,
            'error': None
        }
    
    except requests.exceptions.Timeout:
        return {
            'url': url,
            'status': 'TIMEOUT',
            'status_code': 0,
            'response_time': TIMEOUT,
            'error': 'Request timeout'
        }
    
    except requests.exceptions.ConnectionError:
        return {
            'url': url,
            'status': 'DOWN',
            'status_code': 0,
            'response_time': 0,
            'error': 'Connection failed'
        }
    
    except Exception as e:
        return {
            'url': url,
            'status': 'ERROR',
            'status_code': 0,
            'response_time': 0,
            'error': str(e)
        }


def log_downtime(result):
    """Log downtime events to file"""
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    url = result['url']
    status = result['status']
    error = result.get('error', '')
    
    log_msg = f"{timestamp} - {url} - {status}"
    if error:
        log_msg += f" - {error}"
    
    with open(LOG_FILE, 'a') as f:
        f.write(log_msg + '\n')


def format_output(result):
    """Format monitoring output"""
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    url = result['url']
    status = result['status']
    response_time = result['response_time']
    
    # Color coding
    if status == 'UP':
        status_display = f"✓ {status}"
        if response_time > 0:
            status_display += f" ({response_time:.2f}s)"
    else:
        status_display = f"✗ {status}"
        if result.get('error'):
            status_display += f" - {result['error']}"
    
    return f"[{timestamp}] {url:50s} - {status_display}"


def run_monitor():
    """Main monitoring loop"""
    sites = load_sites()
    
    if not sites:
        print("No sites to monitor. Exiting.")
        return
    
    print("="*80)
    print("Uptime Monitor Started")
    print("="*80)
    print(f"Monitoring {len(sites)} sites")
    print(f"Check interval (seconds): {CHECK_INTERVAL}s")
    print(f"Timeout: {TIMEOUT}s")
    print("="*80)
    print()
    
    try:
        while True:
            for site in sites:
                result = check_site(site)
                
                # Display result
                print(format_output(result))
                
                # Log if down
                if result['status'] != 'UP':
                    log_downtime(result)
                
                # Warn on slow response
                elif result['response_time'] > MAX_RESPONSE_TIME:
                    print(f"  ⚠ Warning: Slow response time")
            
            print()
            time.sleep(CHECK_INTERVAL)
    
    except KeyboardInterrupt:
        print("\n\nMonitoring stopped by user")
        print("="*80)


if __name__ == "__main__":
    run_monitor()
