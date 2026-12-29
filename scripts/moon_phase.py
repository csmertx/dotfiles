#!/usr/bin/env python3
import math
from datetime import date
from astral import moon

# Returns 0.0 to 27.99 (0 = New Moon, 14 = Full Moon)
phase = moon.phase(date.today())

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

print(f"Moon: {illumination}% {label} ️ ")
