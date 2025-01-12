# Uptime Monitor

Simple website and API uptime monitoring tool with logging and alerting capabilities.

## Overview

Built to learn about monitoring systems and DevOps practices. This tool continuously checks the availability of websites and APIs, logs response times, and can alert on downtime.

## Features

- Continuous health monitoring
- Response time tracking
- Downtime logging
- Configurable check intervals
- Multiple URL support
- Simple configuration via text file

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

1. Add URLs to monitor in `sites.txt` (one per line)
2. Run the monitor:
```bash
python monitor.py
```

## Configuration

### sites.txt
Add websites and APIs to monitor:
```
https://example.com
https://api.example.com/health
https://myapp.com
```

### config.py
Adjust monitoring parameters:
```python
CHECK_INTERVAL = 30  # seconds between checks
TIMEOUT = 5          # request timeout
```

## Output

Monitor displays real-time status:
```
[2025-01-15 10:30:00] https://example.com - UP (0.23s)
[2025-01-15 10:30:01] https://api.example.com - UP (0.15s)
```

Downtime is logged to `downtime.log`:
```
2025-01-15 10:30:00 - https://example.com - DOWN
```

## Use Cases

- Monitor production services
- Track API availability
- Learn about uptime monitoring
- Practice DevOps concepts

## Future Plans

- Email/SMS alerts
- Web dashboard
- Docker containerization
- Prometheus metrics export
- Slack notifications

## Requirements

- Python 3.6+
- requests library

## License

MIT

## Contributing

Feel free to open issues or submit pull requests with improvements.

## Acknowledgments

Built while learning DevOps and monitoring practices. Inspired by tools like Uptime Robot and Pingdom.
