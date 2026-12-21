# Py.learning
 
My Python learning repository, including **arial**, a terminal audio visualiser.
 
## Python basics
 
The fundamentals behind this repository.
 
**Variables and data types:** `int`, `float`, `str`, `bool`. A variable's type is set by the value you assign.
 
**Input and output:** `input()` reads text from the user, `print()` shows output.

**Operators:** arithmetic (`+ - * / // % **`), comparison (`== != < >`), logical (`and or not`).
 
**Conditions and loops:** `if`, `elif`, `else` for decisions; `for` and `while` for repetition.
 
**Collections:** list (ordered, changeable), tuple (ordered, fixed), set (unique items), dictionary (key-value pairs).
 
**Functions:** reusable blocks of code defined with `def`.
 
**Modules and packages:** `import` brings in existing code; `pip` installs packages.
 
```python
def greet(name):
    return f"Hello, {name}!"
 
for person in ["Asha", "Ravi"]:
    print(greet(person))
```


## arial

arial listens to your system audio and draws live frequency bars directly in the terminal.

### Features

- Captures system audio through loopback using `soundcard`
- Frequency analysis with NumPy FFT
- Log-spaced frequency bars
- Attack and gravity smoothing for fluid movement
- Runs entirely in the terminal

### Requirements

- Python 3 with `pip`
- A working audio output device
- `soundcard` and `numpy`

### Installation

Install from PyPI:

```bash
pip install arial-cli
```

The package is named `arial-cli`, and the command it provides is `arial`.

### Run

Play some music or a video, then run:

```bash
arial
```

Press `Ctrl+C` to stop.

### Install from source

```bash
git clone https://github.com/Daksh-720/Py.learning.git
cd Py.learning/arial-project/arial-cli
pip install .
arial
```

To keep your code changes live while developing, use `pip install -e .` instead of `pip install .`.

### Troubleshooting

**`arial` is not recognised:** Python's scripts folder may not be on your `PATH`. You can run it as a module instead:

```bash
python -m arial.main
```

**Bars are not moving:** Make sure audio is playing through your default output device.

**`externally-managed-environment` error on Linux:** Install inside a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install arial-cli
arial
```

### Project structure

```
arial-project/
└── arial-cli/
    ├── pyproject.toml
    ├── README.md
    └── arial/
        ├── __init__.py
        └── main.py
```
