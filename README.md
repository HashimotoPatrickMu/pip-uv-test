# Test Pip UV Package

A minimal Python package for testing pip and uv installation with dynamic development mode. 

## Project Structure
```
pip-uv-test/
├── src/
│   └── test_pip_uv/
│       ├── __init__.py
│       ├── calculator.py
│       └── utils.py
├── pyproject.toml
├── setup.cfg
├── README.md
└── test_package.py
```

## Installation

### Using pip

1. Create and activate a virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  
```

2. Install the package in development mode:
```bash
pip install -e .
```

### Using uv

1. Create and activate a virtual environment (recommended):
```bash
python3 -m venv venv_uv
source venv_uv/bin/activate  
```

2. Install the package in development mode:
```bash
uv pip install -e .
```

## Usage

### Testing the Package
After installation, you can run the test script to verify the package works correctly:

```bash
python test_package.py
```

### Using the Package in Your Code

```python
from test_pip_uv import __version__
from test_pip_uv.calculator import add, subtract, multiply, divide
from test_pip_uv.utils import greet, get_version

# Use the calculator functions
result = add(5, 3)
print(f"5 + 3 = {result}")

# Use the utility functions
print(greet("User"))
print(f"Package version: {get_version()}")
```

## Dynamic Development Mode

The package is installed in **editable mode** (-e flag), which means:

## Package Contents

### calculator.py
- `add(a, b)`: Add two numbers
- `subtract(a, b)`: Subtract b from a
- `multiply(a, b)`: Multiply two numbers
- `divide(a, b)`: Divide a by b

### utils.py
- `greet(name)`: Return a greeting message
- `get_version()`: Get the current package version

## UV Package Manager Usage Guide

### 1. Installation Methods

#### macOS/Linux
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. Basic Commands

#### Install Packages
```bash
# Install a single package
uv pip install package_name

# Install specific version
uv pip install package_name==version

# Install from requirements.txt
uv pip install -r requirements.txt

# Install in development mode
uv pip install -e .
```

#### Uninstall Packages
```bash
# Uninstall a single package
uv pip uninstall package_name

# Uninstall multiple packages
uv pip uninstall package_name1 package_name2
```

#### List Installed Packages
```bash
# List all installed packages
uv pip list

# Check for outdated packages
uv pip list --outdated
```

#### Show Package Information
```bash
# Show detailed package information
uv pip show package_name
```

### 3. Upgrade Methods

#### Upgrade UV Itself
```bash
# Self-update command
uv self update
```

#### Upgrade Installed Packages
```bash
# Upgrade a single package
uv pip install --upgrade package_name

# Upgrade all outdated packages
uv pip install --upgrade $(uv pip list --outdated | awk '{print $1}' | tail -n +2)
```

### 4. China Mirror Configuration

#### Temporary Use of Mirror
```bash
uv pip install package_name --index-url https://pypi.tuna.tsinghua.edu.cn/simple
```

#### Permanent Configuration (Linux/macOS)
```bash
# Create configuration directory
mkdir -p ~/.config/uv

# Create configuration file
cat > ~/.config/uv/config.toml << EOF
[registries.pypi]
url = "https://pypi.tuna.tsinghua.edu.cn/simple"
EOF
```

#### refer to [UV China Mirror](https://uv.oaix.tech/blog/2025/06/17/quickly-set-uv-package-index-is-china-mirror/) for more details.

### 5. Other Useful Features

#### Project Initialization
```bash
# Create a new Python project
uv init
```

#### Run Commands
```bash
# Run Python script in current environment
uv run python script.py
```

#### Python Version Management
```bash
# Install specific Python version
uv python install 3.12
```