#!/bin/bash

# Check disk usage and alert if over 80%
usage=$(df / | grep -v Filesystem | awk '{print $5}' | sed 's/%//g')

if [ "$usage" -gt 80 ]; then
    echo "ALERT: Disk usage is over 80% ($usage%)"
    # You could add an email notification here, e.g.:
    # echo "Disk usage is high: $usage%" | mail -s "Disk Alert" admin@example.com
else
    echo "Disk usage is OK ($usage%)"
fi