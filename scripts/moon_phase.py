#!/usr/bin/env python3
import math
from datetime import datetime, timedelta, timezone
from astral import moon

# Current UTC timestamp and fraction of the current day elapsed
now = datetime.now(timezone.utc)
today = now.date()
day_fraction = (now.hour * 3600 + now.minute * 60 + now.second) / 86400.0

# Interpolate between today's and tomorrow's 00:00 UTC phase values
p_today = moon.phase(today)
p_tomorrow = moon.phase(today + timedelta(days=1))
if p_tomorrow < p_today:
    p_tomorrow += 28.0  # Handle wrap-around past New Moon

phase = (p_today + (p_tomorrow - p_today) * day_fraction) % 28.0

# Convert 0–28 phase index to radians (0 = New, pi = Full) and compute %
angle = (phase / 28.0) * 2 * math.pi
illumination = round((1 - math.cos(angle)) / 2 * 100)

if phase < 1.0 or phase >= 27.0:
    label = "🔦 🌑"
elif phase < 6.5:
    label = "🌒"
elif phase < 8.0:
    label = "🌓"
elif phase < 13.5:
    label = "🌔"
elif phase < 15.0:
    label = "🐺 🌕"
elif phase < 20.5:
    label = "🌖"
elif phase < 22.0:
    label = "🌗"
else:
    label = "🌘"

print(f"Moon: {illumination}% {label} |")
