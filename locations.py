import time
import matplotlib.pyplot as plt
import math

FILE_PATH = r"C:\Users\linib\OneDrive\Documents\GitHub\Desynced\output.txt"

plt.ion()
fig, ax = plt.subplots(figsize=(6,6))

while True:
    try:
        with open(FILE_PATH, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print("File not found, waiting...")
        time.sleep(0.5)
        continue

    coords = []

    for line in lines:
        line = line.strip()
        if not line:
            continue
        try:
            x_str, y_str = line.split(",")
            coords.append((float(x_str), float(y_str)))
        except ValueError:
            print(f"Skipping malformed line: {line}")
            continue

    if not coords:
        time.sleep(0.1)
        continue

    # First coordinate is "your location"
    my_x, my_y = coords[0]

    # Translate all coordinates relative to your location
    rel_coords = [(x - my_x, y - my_y) for x, y in coords]

    # Clear plot
    ax.clear()
    ax.set_title("Relative Player Coordinates (Radar View)")
    ax.set_xlabel("X Relative")
    ax.set_ylabel("Y Relative")
    ax.grid(True)
    ax.set_aspect('equal', adjustable='box')

    # Draw a circle around origin
    circle_radius = max(max(abs(x) for x,_ in rel_coords), max(abs(y) for _,y in rel_coords)) + 1
    circle = plt.Circle((0, 0), circle_radius, color='grey', fill=False, linestyle='--')
    ax.add_patch(circle)

    # Plot players
    for i, (x, y) in enumerate(rel_coords):
        if i == 0:
            ax.scatter(x, y, c='blue', marker='o', s=100, label="You")  # Your location
        else:
            ax.scatter(x, y, c='red', marker='o', s=50)
            ax.text(x, y, str(i), color='black', fontsize=8)

    ax.set_xlim(-circle_radius, circle_radius)
    ax.set_ylim(-circle_radius, circle_radius)
    ax.legend(loc="upper right")

    plt.pause(0.1)
    time.sleep(0.1)
