"""
Configuration for uptime monitor
"""

# Check interval in seconds
CHECK_INTERVAL = 60

# Request timeout in seconds
TIMEOUT = 5

# Files
SITES_FILE = 'sites.txt'
LOG_FILE = 'downtime.log'

# Alert thresholds
ALERT_ON_FIRST_FAILURE = True
MAX_RESPONSE_TIME = 5.0  # seconds
