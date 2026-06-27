#!/bin/bash
cd "$(dirname "$0")"
source venv/bin/activate

python3 dashboard/app.py &
python3 system/watchdog/watchdog.py &
