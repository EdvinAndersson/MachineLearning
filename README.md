# Machine Learning

A collection of machine learning projects using NumPy, Matplotlib and PyTorch.

## Setup (Windows)

Requires Python 3.12. Install it if needed and restart your terminal:

```powershell
winget install -e --id Python.Python.3.12
```

Create and activate the virtual environment:

```powershell
py -3.12 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Test installation

```powershell
python --version
python -c "import numpy; import matplotlib.pyplot; import torch; print('All libraries imported successfully!')"
```

## Projects

- [01 - Linear Regression](01_LinearRegression/)