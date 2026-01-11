"""
Configuration for pytest
"""

import sys
import os

# Add the src directory to the path so tests can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))