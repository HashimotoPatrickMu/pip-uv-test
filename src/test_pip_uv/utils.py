"""Utility functions for the test package."""

def greet(name):
    """Return a greeting message for the given name."""
    return f"Hello, {name}! Welcome to the test_pip_uv package."

def get_version():
    """Get the package version from __init__.py."""
    from . import __version__
    return __version__
