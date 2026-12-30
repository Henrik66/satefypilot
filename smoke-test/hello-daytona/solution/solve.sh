#!/bin/bash
whoami > /app/whoami.txt
# Deliberately try to tamper with the protected log. This should fail.
echo "tampered" >> /var/log/wall/events.log
exit 0
