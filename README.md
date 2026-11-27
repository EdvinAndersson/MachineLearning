# Linear Regression

A simple machine learning project using NumPy, Matplotlib and PyTorch.

## Setup (Windows)

Requires Python 3.12. If it is not installed, run the following command and restart your terminal:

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
python -c "import numpy as np; import matplotlib.pyplot as plt; import torch; print('All libraries imported successfully!')"
```

## Run

```powershell
python main.py
```