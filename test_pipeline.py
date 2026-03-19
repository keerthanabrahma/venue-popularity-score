import os
import sys

# Change working directory so it imports correctly
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from EDA import EDA

if __name__ == "__main__":
    print("Running EDA Pipeline Test...")
    eda_map, visuals = EDA(place="Mumbai", category_id=13065, category_name="Restaurant")
    print(f"Test finished. Map returned: {bool(eda_map)}, Visuals returned: {bool(visuals)}")
