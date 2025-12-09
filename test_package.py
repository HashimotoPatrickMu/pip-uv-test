"""Test script to verify the package installation and dynamic development mode."""

from test_pip_uv import __version__
from test_pip_uv.calculator import add, subtract
from test_pip_uv.utils import greet

# Test basic functionality
print(f"Package version: {__version__}")
print(f"Addition result: {add(5, 3)}")
print(f"Subtraction result: {subtract(10, 4)}")
print(greet("Developer"))

print("\nPackage installed successfully! Try modifying the source code and running this test again to see dynamic updates.")
