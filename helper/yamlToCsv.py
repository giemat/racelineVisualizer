import yaml
import math
import csv
import argparse

parser = argparse.ArgumentParser(description='Convert YAML to CSV for raceline visualization.')
parser.add_argument('track_number', type=int, help='The track number to process')
args = parser.parse_args()

track_number = args.track_number
directory = 'track_dataset/'
boundary_path = f'{directory}boundaries_{track_number}.yaml'
cone_map_path = f'{directory}cone_map_{track_number}.yaml'
output_csv_path = f'{directory}centerline_{track_number}.csv'

# 1. Load the YAML files
with open(boundary_path, 'r') as f:
    boundaries = yaml.safe_load(f)

with open(cone_map_path, 'r') as f:
    cones = yaml.safe_load(f)

left_ids = boundaries['left']
right_ids = boundaries['right']

# 2. Match up to the shortest boundary list to avoid IndexErrors
min_len = min(len(left_ids), len(right_ids))

# 3. Calculate and write to CSV
with open(output_csv_path, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['x', 'y', 'inner_width', 'outer_width'])
    
    for l_id in left_ids:
        lx, ly = cones[l_id]
        
        closest_dist = float('inf')
        best_rx, best_ry = 0, 0
        
        # Search the entire right side for the nearest cone
        for r_id in right_ids:
            rx, ry = cones[r_id]
            dist = math.hypot(lx - rx, ly - ry)
            
            if dist < closest_dist:
                closest_dist = dist
                best_rx = rx
                best_ry = ry
                
        # Calculate the centerline point (midpoint of the two closest cones)
        cx = (lx + best_rx) / 2.0
        cy = (ly + best_ry) / 2.0
        
        # The width to each side is exactly half the total distance between the cones
        width = closest_dist / 2.0
        
        # Write rounded values to CSV
        writer.writerow([round(cx, 4), round(cy, 4), round(width, 4), round(width, 4)])

print(f"Transformation complete! Check {output_csv_path} for the centerline data.")