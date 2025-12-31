#!/usr/bin/env python3
"""
Entry point for the CLI Todo Application
This script allows running the application from the project root
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from main import main

if __name__ == "__main__":
    main()