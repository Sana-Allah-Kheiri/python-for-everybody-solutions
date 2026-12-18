# python-for-everybody-solutions

> My exercises, notes, and Python scripts from the **[Python for Everybody Specialization](https://www.coursera.org/specializations/python)** by Dr. Charles Severance on Coursera — shared to help fellow learners.

[![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Course](https://img.shields.io/badge/Course-Python%20for%20Everybody-0056D2?logo=coursera&logoColor=white)](https://www.coursera.org/specializations/python)
[![License: MIT](https://img.shields.io/badge/License-MIT-success.svg)](LICENSE)

---

## About This Repository

Welcome! 👋 I recently completed the **Programming for Everybody (Getting Started with Python)** course and the full **Python for Everybody** specialization taught by **Dr. Charles Russel Severance (Dr. Chuck)**.

This public repository contains:

- ✅ My solutions to assignments and exercises
- ✅ Practice scripts and mini-projects I built while learning
- ✅ Short notes on tricky concepts
- ✅ Code snippets you can run, remix, and learn from

> **For learners, not copy-pasters:** Use this repo to *understand* — read the code, run it, break it, and rewrite it in your own style. That's how Dr. Chuck would want you to learn. 😉

---

## The Course

- **Platform:** [Coursera](https://www.coursera.org/specializations/python)
- **Instructor:** Dr. Charles Severance — University of Michigan
- **Specialization:** [Python for Everybody](https://www.coursera.org/specializations/python)
- **Official Book (Free):** [Python for Everybody — py4e.com](https://www.py4e.com/book.php) | [py4e.com](https://www.py4e.com/)
- **Start Here Course:** [Programming for Everybody (Getting Started with Python)](https://www.coursera.org/learn/python)

### What you'll learn

| Course | Topics | Folder |
| :--- | :--- | :--- |
| 1. Programming for Everybody (Getting Started with Python) | Variables, expressions, conditionals, loops, functions | [`01-getting-started-with-python/`](01-getting-started-with-python/) |
| 2. Python Data Structures | Lists, dictionaries, tuples, strings, files | [`02-python-data-structures/`](02-python-data-structures/) |
| 3. Using Python to Access Web Data | Internet, HTTP, JSON, XML, APIs, web scraping | [`03-using-python-to-access-web-data/`](03-using-python-to-access-web-data/) |
| 4. Using Databases with Python | SQL, SQLite, relational databases | [`04-using-databases-with-python/`](04-using-databases-with-python/) |
| 5. Capstone: Retrieving, Processing, and Visualizing Data with Python | End-to-end data project | [`05-capstone/`](05-capstone/) |

> If you're only doing Course 1 right now, start in the `01-` folder — that's where most beginners land.

---

## Repository Structure

```text
python-for-everybody-solutions/
├── README.md                              # ← You are here
├── LICENSE
├── 01-getting-started-with-python/
│   ├── 01_variables_and_expressions/
│   ├── 02_conditionals/
│   ├── 03_loops_and_iterations/
│   ├── 04_functions/
│   └── assignments/                       # Course exercises
├── 02-python-data-structures/
│   ├── strings/
│   ├── lists/
│   ├── dictionaries/
│   ├── tuples/
│   └── files/
├── 03-using-python-to-access-web-data/
├── 04-using-databases-with-python/
├── 05-capstone/
└── exercises/                             # Extra practice & mini-scripts
    ├── payroll_calculator.py
    ├── grade_calculator.py
    └── ...
```

---

## Prerequisites

- Python **3.10+** — [python.org/downloads](https://www.python.org/downloads/)
- A code editor — [VS Code](https://code.visualstudio.com/) recommended
- No paid libraries needed for Courses 1–2. Later courses may use `requests`, `beautifulsoup4`, `sqlite3` (built-in).

## Getting Started

```bash
# 1. Clone this repo
git clone https://github.com/YOUR-USERNAME/python-for-everybody-solutions.git
cd python-for-everybody-solutions

# 2. (Recommended) Create a virtual environment
python -m venv venv

# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

# 3. Run any script, for example:
python 01-getting-started-with-python/assignments/payroll.py
```

> 💡 **Tip from Dr. Chuck:** Type every program yourself — don't just copy-paste. Typing is where the learning happens.

---

## Featured Exercises

<!-- ✏️ EDIT ME: Link your best 3-5 scripts here once uploaded -->

- [`exercises/grade_calculator.py`](exercises/grade_calculator.py) — Converts a numeric score (0.0–1.0) into a letter grade
- [`exercises/payroll_calculator.py`](exercises/payroll_calculator.py) — Calculates overtime pay (time-and-a-half after 40 hours)
- [`exercises/largest_number.py`](exercises/largest_number.py) — Finds the largest number in a list without using `max()`

---
## In case you want to use NumPy arrays and max min function in Season five of first course, you will encounter many frustrating issues, so use the following Troubleshooting guidelines 

# Troubleshooting NumPy DLL Import Errors on Windows

**Issue:** `ImportError: DLL load failed while importing _multiarray_umath`

**Environment:** Windows 10, 64-bit, Python 3.12, VS Code, PowerShell  
**Project:** `Python4EveryBodyBySeveranceMichigan`  
**Resolution achieved:** NumPy 2.3.0 successfully installed and imported.

---

## 1. Understanding the problem

NumPy is a Python library that relies on compiled binary extensions written in C and other low-level languages.

When you encounter an error such as:

```text
ImportError: DLL load failed while importing _multiarray_umath:
A dynamic link library (DLL) initialization routine failed.
```

it means Python found NumPy's compiled extension but could not initialize it successfully.

Possible causes include:

- An incompatible NumPy version or binary wheel.
- Missing or damaged Microsoft Visual C++ runtime dependencies.
- Python interpreter or architecture incompatibility.
- Operating-system compatibility limitations.
- Other missing or conflicting DLL dependencies.

**Important:** This error does not necessarily mean NumPy is incorrectly installed. A successful installation does not guarantee a successful import.

---

## 2. Step 1 — Identify the Python interpreter

Before troubleshooting, establish which Python installation your terminal is actually using.

Run:

```powershell
python --version
python -c "import sys; print(sys.executable)"
```

To inspect available Python installations:

```powershell
py -0p
```

Check that VS Code is using the intended interpreter.

For this project, our virtual environment was:

```text
C:\Users\Paratopic\Documents\Python4EveryBodyBySeveranceMichigan\.venv\Scripts\python.exe
```

**VS Code:** Press `Ctrl + Shift + P`, select `Python: Select Interpreter`, and choose the project's `.venv` interpreter.

---

## 3. Step 2 — Create or activate a virtual environment

Using a virtual environment prevents dependencies from different projects and Python installations from interfering with each other.

Navigate to your project:

```powershell
cd C:\Users\Paratopic\Documents\Python4EveryBodyBySeveranceMichigan
```

Create a virtual environment if one does not already exist:

```powershell
py -3.12 -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

You should see `(.venv)` at the beginning of your PowerShell prompt.

Upgrade the packaging tools:

```powershell
python -m pip install --upgrade pip setuptools wheel
```

**Note:** If PowerShell prevents activation because of its execution policy, you can use the following temporary setting for the current terminal session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again.

---

## 4. Step 3 — Check Python's wheel compatibility

NumPy distributes precompiled binary packages called wheels.

Check which wheel formats your Python installation supports:

```powershell
python -m pip debug --verbose
```

Look for:

```text
Compatible tags:
  cp312-cp312-win_amd64
```

This tag indicates compatibility with:

- `cp312`: CPython 3.12.
- `win_amd64`: 64-bit Windows.
- `cp312`: The corresponding CPython ABI.

In our troubleshooting session, this tag was present.

**Important:** Compatible wheel tags establish that pip can select a matching package format. They do not guarantee that all required DLLs will load successfully.

---

## 5. Step 4 — Check Microsoft Visual C++ Redistributable

NumPy's compiled extensions may depend on Microsoft's Visual C++ runtime libraries.

Check whether the x64 runtime is registered:

```powershell
Get-ItemProperty `
'HKLM:\SOFTWARE\Microsoft\VisualStudio\14.0\VC\Runtimes\x64' `
-ErrorAction SilentlyContinue |
Select-Object Installed, Version
```

Our result was:

```text
Installed Version
--------- -------
        1 v14.44.35211.00
```

This confirmed that the x64 Visual C++ Redistributable was installed.

If it is missing, install the official Microsoft x64 redistributable:

https://aka.ms/vc14/vc_redist.x64.exe

Restart Windows if required.

**Note:** A registered runtime does not prove that every dependency is healthy. If the problem persists, consider repairing the redistributable or investigating the actual missing DLL.

---

## 6. Step 5 — Install NumPy using a precompiled wheel

This was the decisive step in our troubleshooting.

Initially, NumPy 2.5.5 was installed, but importing it produced the `_multiarray_umath` DLL initialization error.

We then tested an earlier version.

First, remove the existing NumPy installation:

```powershell
python -m pip uninstall numpy -y
```

Install NumPy 2.3.0, explicitly requiring a precompiled binary wheel:

```powershell
python -m pip install --no-cache-dir --only-binary=:all: numpy==2.3.0
```

Explanation:

| Argument | Purpose |
|---|---|
| `--no-cache-dir` | Avoids reusing cached package files. |
| `--only-binary=:all:` | Prevents pip from falling back to source compilation. |
| `numpy==2.3.0` | Installs the exact NumPy version we tested. |

Our installation output confirmed that pip downloaded:

```text
numpy-2.3.0-cp312-cp312-win_amd64.whl
```

and successfully installed NumPy 2.3.0.

**Why use `--only-binary=:all:`?**

Without it, pip may attempt to build NumPy from source if it cannot find a compatible wheel. That can require C/C++ compilers and additional build dependencies.

During our earlier attempt, source compilation failed because the necessary compiler tools were unavailable.

---

## 7. Step 6 — Verify the NumPy installation

Never assume that a successful `pip install` means the library works.

Run:

```powershell
python -c "import numpy as np; print(np.__version__); print(np.arange(5))"
```

Our successful output:

```text
2.3.0
[0 1 2 3 4]
```

Then inspect the installed package:

```powershell
python -m pip show numpy
```

This displays its version, installation location, and package metadata.

For a more complete environment check:

```powershell
python -c "import sys, numpy; print('Python:', sys.version); print('Executable:', sys.executable); print('NumPy:', numpy.__version__); print('NumPy location:', numpy.__file__)"
```

---

## 8. Step 7 — Test actual NumPy operations

Importing NumPy is the first test. Next, verify that basic operations work.

```python
import numpy as np

a = np.array([1, 2, 3, 4, 5])

print("Array:", a)
print("Mean:", np.mean(a))
print("Standard deviation:", np.std(a))
print("Matrix multiplication:", np.dot(a, a))
```

Expected results:

```text
Array: [1 2 3 4 5]
Mean: 3.0
Standard deviation: 1.4142135623730951
Matrix multiplication: 55
```

If these operations work, the basic NumPy functionality is operational.

---

## 9. Step 8 — Install the remaining data-science libraries

After confirming NumPy works, install the other required packages:

```powershell
python -m pip install pandas matplotlib scipy scikit-learn jupyter
```

Verify their imports:

```powershell
python -c "import numpy, pandas, matplotlib, scipy, sklearn; print('All imports successful!')"
```

If another library fails, investigate that library's error separately rather than assuming NumPy is still broken.

---

## 10. Troubleshooting decision table

| Symptom | Recommended action |
|---|---|
| Wrong Python interpreter | Select the correct VS Code interpreter. |
| Wrong Python architecture | Use a compatible 64-bit Python installation. |
| No compatible wheel found | Check `python -m pip debug --verbose` and package support. |
| Pip attempts source compilation | Use `--only-binary=:all:` and investigate wheel availability. |
| Visual C++ runtime missing | Install the official x64 redistributable. |
| DLL initialization fails | Check runtime dependencies, OS compatibility, and NumPy version. |
| One NumPy version fails but another works | Pin the working version and investigate compatibility differences. |
| NumPy imports but operations fail | Test basic operations and inspect the complete traceback. |

---

## 11. Commands to remember

These are the most useful commands from the entire troubleshooting process.

```powershell
# Identify Python
python --version
python -c "import sys; print(sys.executable)"
py -0p

# Activate the virtual environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip tools
python -m pip install --upgrade pip setuptools wheel

# Check compatible wheel tags
python -m pip debug --verbose

# Check installed NumPy
python -m pip show numpy

# Uninstall NumPy
python -m pip uninstall numpy -y

# Install a specific binary-only NumPy version
python -m pip install --no-cache-dir --only-binary=:all: numpy==2.3.0

# Verify NumPy
python -c "import numpy as np; print(np.__version__); print(np.arange(5))"
```

---

## 12. Final lessons learned

1. **Always verify the interpreter first.** Multiple Python installations can cause package-management confusion.
2. **Use virtual environments.** Keep project dependencies isolated.
3. **Understand wheel compatibility.** Python version, ABI, and operating-system architecture matter.
4. **Do not immediately assume a missing Visual C++ runtime.** Check it first.
5. **Prefer precompiled wheels.** Source compilation is unnecessary when a compatible wheel is available.
6. **Test imports, not just installations.** `pip install` success is not proof that a compiled extension works.
7. **Pin known-working versions.** Stability is more important than automatically installing the newest release.
8. **Keep a record of working environments.** Save Python and package versions in a `requirements.txt` file.

### Our final working configuration

| Component | Working configuration |
|---|---|
| Operating system | Windows 10, 64-bit |
| Python | 3.12.7 (actual venv interpreter) |
| Virtual environment | `.venv` |
| NumPy | 2.3.0 |
| Visual C++ Redistributable | x64 v14.44.35211.00 |
| NumPy wheel | `cp312-cp312-win_amd64` |
| Import test | Passed |
| Basic numerical operations | Passed |

**Final conclusion:** In this particular case, installing NumPy 2.3.0 using a precompiled CPython 3.12 Windows x64 wheel resolved the DLL import failure. We did not establish the precise underlying cause of the failure with NumPy 2.5.5.

**Recommended preventive measure:** Once your project dependencies are working, record them:

```powershell
python -m pip freeze > requirements.txt
```

You can later recreate the project's package environment using:

```powershell
python -m pip install -r requirements.txt
```

Keep this file under version control so you have a reproducible record of your working environment.

---

*Document last updated: December 17, 2026*  
*Project: Python4EveryBodyBySeveranceMichigan*  
*Troubleshooting outcome: Resolved*



## How to Use This Repo

1. **Find** the topic you're stuck on
2. **Read** the script top-to-bottom, commenting anything unclear
3. **Run** it and change the inputs — see what breaks
4. **Rewrite** it in your own words/style before moving on
5. **Check** the official course/book if you're still stuck: [py4e.com](https://www.py4e.com/)

Stuck on the same exercise for >1 hour? Post in the course discussion forums — that's what they're for.

---

## Contributing

PRs and forks are welcome — especially:

- Clearer comments / docstrings
- Alternative simpler solutions (same exercise, different approach)
- New practice exercises for beginners
- Fixes for typos or bugs

Please keep solutions beginner-friendly: no fancy one-liners that a Course 1 learner couldn't explain line-by-line.

---

## Disclaimer

This is a personal study repository of my own solutions for learning purposes. It is **not** affiliated with, endorsed by, or sponsored by the University of Michigan, Dr. Charles Severance, Coursera, or py4e.com. All course materials remain © their respective owners. Please complete assignments honestly in your own words for your own certificate.

---

## License

MIT — see [`LICENSE`](LICENSE). Run it, learn from it, build on it. A ⭐ star is appreciated if this helped you!

---

## ACKNOWLEDGMENTS

Huge thanks to **Dr. Charles Severance (Dr. Chuck)** for making Python accessible to everybody, and to the Coursera community for the questions that helped me debug more than once.

> *"Programming is about learning how to think, and figuring out how to solve problems."* — inspired by Dr. Chuck's teaching philosophy

---

<p align="center"><i>Happy learning — and remember: write code every day, even if it's just 10 minutes. 🐍</i></p>
