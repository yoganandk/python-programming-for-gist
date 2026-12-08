# Introducing Python

<img src="https://docs.python.org/3/_static/py.svg" alt="Python logo" width="60">

---

## 1. What is Python?

Python is a **general-purpose programming language**. You can use it to analyze data, build websites, automate tasks, and run GIS workflows.

| Feature | What it means for you |
|---|---|
| **Simple and readable** | Code looks close to plain English, so it is easier to learn and to review |
| **Free and open source** | Anyone can install and use it |
| **Cross-platform** | Python runs on Windows, macOS, and Linux (but ArcGIS Pro and ArcPy run only on Windows) |
| **Interpreted** | You run code line by line or file by file, with no separate compile step |
| **Object oriented** | Everything in Python is an object with properties and methods. You will see this with ArcPy classes in Module 3 |
| **Large ecosystem** | Thousands of packages (such as ArcPy) add new capabilities |

Learn more at [python.org](https://python.org).

---

## 2. A short history

| Year | Event |
|---|---|
| 1991 | [Guido van Rossum](https://github.com/gvanrossum) releases the first version of Python |
| 2000 | Python 2 is released. ArcMap (ArcGIS Desktop) uses Python 2 |
| 2008 | Python 3 is released. It is **not** backward compatible with Python 2. ArcGIS Pro uses Python 3 |
| 2020 | Python 2 reaches end of life and is no longer supported |

Older ArcMap scripts were written in **Python 2.7**. You will still find this code online, and AI tools sometimes suggest it. A quick giveaway is `print "hello"` (Python 2) instead of `print("hello")` (Python 3).

**Fun fact:** the name comes from the comedy group Monty Python, not the snake.

---

## 3. Why GIS professionals use Python

- **Automation:** run the same workflow on 50 counties instead of clicking through it 50 times
- **Reproducibility:** a script records exactly what you did, so you or others can run it again
- **Esri support:** Python is the scripting language of ArcGIS Pro, through the ArcPy package
- **Careers:** Python appears in many GIS job postings, alongside SQL

Think of a repetitive task you have done in ArcGIS Pro. By learning Python and the ArcPy package, you will be able to turn a task like that into a tool.