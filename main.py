#!/usr/bin/env python3
"""
Astro Pi Mission Zero 2025/26
Theme: Earth Care - Monitoring Our Planet's Climate

This script displays pixel art images based on ISS humidity levels,
promoting awareness of Earth's diverse ecosystems.
"""

from sense_hat import SenseHat
from time import sleep, time

# Initialize Sense HAT
sense = SenseHat()

# Define colors
B = (0, 0, 0)        # Black
W = (255, 255, 255)  # White
G = (0, 255, 0)      # Green
Bl = (0, 100, 255)   # Blue
Y = (255, 255, 0)    # Yellow
O = (255, 140, 0)    # Orange
LG = (100, 200, 100) # Light Green
DB = (0, 50, 150)    # Dark Blue

# Pixel art: Lush Earth (high humidity - rainforest/ocean)
earth_humid = [
    B, B, Bl, Bl, Bl, W, B, B,
    B, Bl, Bl, G, Bl, Bl, Bl, B,
    Bl, Bl, G, G, G, Bl, Bl, Bl,
    Bl, G, G, LG, G, G, Bl, Bl,
    Bl, Bl, G, Bl, Bl, G, Bl, Bl,
    B, Bl, Bl, Bl, Bl, Bl, Bl, B,
    B, B, Bl, Bl, Bl, Bl, B, B,
    B, B, B, W, W, B, B, B
]

# Pixel art: Dry Earth (low humidity - desert/arid)
earth_dry = [
    B, B, Y, Y, Y, W, B, B,
    B, Y, Y, O, Y, Y, Y, B,
    Y, Y, O, O, O, Y, Y, Y,
    Y, O, O, G, O, O, Y, Y,
    Y, Y, O, Y, Y, O, Y, Y,
    B, Y, Y, Y, Y, Y, Y, B,
    B, B, Y, Y, Y, Y, B, B,
    B, B, B, W, W, B, B, B
]

# Pixel art: Balanced Earth (moderate humidity)
earth_balanced = [
    B, B, Bl, Bl, Bl, W, B, B,
    B, Bl, Bl, G, G, Bl, Bl, B,
    Bl, Bl, G, G, G, G, Bl, Bl,
    Bl, G, G, LG, G, G, Bl, Bl,
    Bl, Bl, G, Bl, Bl, G, Bl, Bl,
    B, Bl, Bl, Bl, Bl, Bl, Bl, B,
    B, B, Bl, Bl, Bl, Bl, B, B,
    B, B, B, Bl, Bl, B, B, B
]

def main():
    """Main function to run the 30-second display."""
    
    # Clear the display and set low light mode
    sense.clear()
    sense.low_light = True
    
    # Display opening message
    sense.show_message("Earth Care ISS", scroll_speed=0.05, text_colour=(0, 255, 0))
    
    # Record start time
    start_time = time()
    
    # Run for 30 seconds
    while time() - start_time < 30:
        # Read humidity sensor
        humidity = sense.get_humidity()
        
        # Display different images based on humidity levels
        if humidity > 50:
            # High humidity - show lush Earth
            sense.set_pixels(earth_humid)
        elif humidity < 30:
            # Low humidity - show dry Earth
            sense.set_pixels(earth_dry)
        else:
            # Moderate humidity - show balanced Earth
            sense.set_pixels(earth_balanced)
        
        # Wait 2 seconds before checking again
        sleep(2)
        
        # Check if we're within last 5 seconds
        if time() - start_time >= 25:
            break
    
    # Display closing message
    sense.show_message("Protect Our Planet!", scroll_speed=0.05, text_colour=(0, 150, 255))
    
    # Clear display
    sense.clear()

# Run the main function
if __name__ == "__main__":
    main()
