import math
import csv

# FSG Regulations
R = 9.125 
right_center = (9.125, 0.0)
left_center = (-9.125, 0.0)
inner_width = 1.5
outer_width = 1.5

# Step intervals for path density
resolution_deg = 5
resolution_straight = 1 # Meters

waypoints = []

# 1. Entry Straight (-15m to -1m to avoid overlapping the 0,0 start point)
for y in range(-15, 0, resolution_straight):
    waypoints.append((0.000, float(y), inner_width, outer_width))

# 2. Right Circle (2 Laps, Clockwise)
# Lap 1: Start at origin (180 deg) down to -175 deg
for angle in range(180, -180, -resolution_deg):
    rad = math.radians(angle)
    x = right_center[0] + R * math.cos(rad)
    y = right_center[1] + R * math.sin(rad)
    waypoints.append((round(x, 3), round(y, 3), inner_width, outer_width))

# Lap 2: Offset start to avoid duplicating the origin
for angle in range(180 - resolution_deg, -180, -resolution_deg):
    rad = math.radians(angle)
    x = right_center[0] + R * math.cos(rad)
    y = right_center[1] + R * math.sin(rad)
    waypoints.append((round(x, 3), round(y, 3), inner_width, outer_width))

# 3. Left Circle (2 Laps, Counter-Clockwise)
# Lap 1: Re-enters origin (0 deg) up to 355 deg
for angle in range(0, 360, resolution_deg):
    rad = math.radians(angle)
    x = left_center[0] + R * math.cos(rad)
    y = left_center[1] + R * math.sin(rad)
    waypoints.append((round(x, 3), round(y, 3), inner_width, outer_width))

# Lap 2: Offset start to avoid duplicating the origin
for angle in range(resolution_deg, 360, resolution_deg):
    rad = math.radians(angle)
    x = left_center[0] + R * math.cos(rad)
    y = left_center[1] + R * math.sin(rad)
    waypoints.append((round(x, 3), round(y, 3), inner_width, outer_width))

# 4. Exit Straight (1m to 15m to avoid overlapping the final 0,0 point)
for y in range(1, 15 + resolution_straight, resolution_straight):
    waypoints.append((0.000, float(y), inner_width, outer_width))

# Export
with open('fsg_skidpad_full_run.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['x', 'y', 'inner_width', 'outer_width'])
    writer.writerows(waypoints)

print(f"Successfully generated full skidpad run with {len(waypoints)} waypoints.")