# IDEs

---

## What is an IDE?

An **Integrated Development Environment (IDE)** is an application where you write, run, test, and debug code in one place.

| Part | What it does |
|---|---|
| **Editor** | Where you write code, with color highlighting and autocomplete |
| **Interpreter** | Runs your code |
| **Terminal** | A command line inside the IDE |
| **Debugger** | Lets you pause code and inspect what is happening |

Python comes with a basic IDE called **IDLE**. Other popular Python IDEs include PyCharm, Spyder, PyScripter, Wing, and **Visual Studio Code**.

---

## Ways to run Python

| Where | What it is | Good for |
|---|---|---|
| **Python window** in ArcGIS Pro | A command line inside ArcGIS Pro | Quick tests |
| **Jupyter notebooks** in an IDE | Code and text together in cells | Learning and exploring |
| **Standalone scripts (`.py`)** in an IDE | A complete program in one file | Automating repeatable workflows |

---

## Why VS Code?

<img src="https://code.visualstudio.com/assets/branding/code-stable.png" alt="Visual Studio Code logo" width="60">

- **Free** and runs on Windows, macOS, and Linux
- Works with both **Jupyter notebooks** and **`.py` scripts**, so you use one tool for both
- **Git is built in**, for version control
- Widely used in industry, so the skill carries over to your career

---

## Install VS Code

1. Download VS Code from [code.visualstudio.com](https://code.visualstudio.com)
2. Run the installer and accept the defaults
3. Open VS Code

---

## Install the extensions

Extensions add features to VS Code. Open the **Extensions** view (the four-squares icon on the left) and install:

| Extension | Publisher | Why |
|---|---|---|
| **Python** | Microsoft | Runs and edits `.py` files |
| **Jupyter** | Microsoft | Runs notebooks |

Check that the publisher is **Microsoft**. Some extensions have similar names.

---

## Python environments

When you install ArcGIS Pro, it installs its **own copy of Python**. You do not need to install Python separately.

An **environment** is a folder that holds one version of Python plus a set of installed packages. ArcGIS Pro's default environment is called **`arcgispro-py3`**, and it includes **ArcPy**.

---

## Connect VS Code to ArcGIS Pro's Python

1. Press `Ctrl+Shift+P` to open the Command Palette
2. Type **Python: Select Interpreter**
3. Choose **arcgispro-py3**

If `arcgispro-py3` is not in the list, choose **Enter interpreter path** and browse to:

```
C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe
```

The selected interpreter shows in the bottom-right corner of VS Code. If it does not say `arcgispro-py3`, ArcPy will not work.

---

## A quick tour

| Area | What it is for |
|---|---|
| **Explorer** | Your files and folders |
| **Editor** | Where you write code |
| **Terminal** | Command line (View → Terminal) |
| **Status bar** | Bottom of the window; shows your selected interpreter |

---

## Built-in AI features

VS Code includes AI features from GitHub Copilot, such as a chat panel and code suggestions. You may see prompts to sign in to Copilot. If you are not using these features yet, click the **×** to close the chat panel.

Copilot's free plans have monthly usage limits, and heavy use can run out quickly. Check the current limits on GitHub before relying on it. If you have a paid Copilot subscription, or another AI service that works with VS Code, you can sign in with that account instead.