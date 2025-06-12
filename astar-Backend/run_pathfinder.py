#!/usr/bin/env python3
"""
Simple runner script for the A* pathfinding demo
"""
import matplotlib
# Use a non-interactive backend to avoid blocking
matplotlib.use('Agg')

from main import main
import os

if __name__ == "__main__":
    print("Running A* Pathfinding Demo with saved visualizations...")
    # Run the main function but save visualizations instead of displaying them
    main()
    print("Done! Check the saved visualization file.")
