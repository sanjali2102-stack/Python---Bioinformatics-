# Session 3: Modules, Packages and Environments

## Overview
This session introduces Python modules, external packages, and virtual environments, with applications to basic bioinformatics calculations.

## 1. Python Modules

Modules are Python files containing reusable functions and code.

We explored different ways to import modules:

- `import math` — imports the complete module.
- `from math import factorial` — imports a specific function.
- `import math as m` — imports a module using an alias.

## 2. Built-in Modules

The built-in `math` module provides mathematical functions such as:

- `math.sqrt()` — calculates square roots.
- `math.factorial()` — calculates factorials.
- `math.pow()` — calculates powers.

## 3. External Packages and pip

External packages extend Python's functionality.

We installed NumPy using:

```bash
python -m pip install numpy
```

The installed version was checked using:

```bash
python -c "import numpy; print(numpy.__version__)"
```

## 4. NumPy for Bioinformatics

NumPy was used to analyse GC content measurements from five DNA sequences.

Functions explored:

- `np.array()` — creates a NumPy array.
- `np.mean()` — calculates the mean.
- `np.min()` — finds the minimum value.
- `np.max()` — finds the maximum value.

Example output:

```text
GC Content Values: [45.2 51.8 62.4 38.7 49.5]
Mean GC Content: 49.52%
Minimum GC Content: 38.70%
Maximum GC Content: 62.40%
```

## 5. Virtual Environments

Virtual environments provide isolated spaces for installing project-specific packages.

Commands used:

```bash
# Create a virtual environment
python -m venv .venv

# Activate (from project root)
source .venv/bin/activate

# Deactivate
deactivate
```

## 6. Dependency Management

The `requirements.txt` file records the external packages required by the project.

Generate the file:

```bash
python -m pip freeze > requirements.txt
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Files in This Session

| File | Description |
|---|---|
| `modules_intro.py` | Introduction to importing modules |
| `import_methods.py` | Different methods of importing modules |
| `numpy_bioinformatics.py` | Basic GC content statistics using NumPy |
| `requirements.txt` | Records project dependencies |

## Key Takeaways

- Python modules allow code reuse.
- External packages provide specialised functionality.
- NumPy supports efficient numerical computations on biological data.
- Virtual environments isolate project dependencies.
- Requirements files make projects easier to reproduce.
