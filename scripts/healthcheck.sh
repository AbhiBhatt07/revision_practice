#!/bin/bash
# check app answer on /health route

URL="http://localhost:8000/health"

if curl  -fs "$URL" > /dev/null; then
	echo  "UP"
	exit 0
else
	echo "DOWN"
	exit 1
fi
