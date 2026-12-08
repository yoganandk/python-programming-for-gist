# Vibe Coding vs AI-Assisted Coding

---

## Two ways to code with AI

AI chatbots can write working code from a plain-English request. How you use that code makes a big difference.

| | Vibe coding | AI-assisted coding |
|---|---|---|
| **Who is in control** | The AI | You |
| **Do you read the code?** | No; if it runs, it ships | Yes, line by line |
| **When something breaks** | Paste the error back and hope | Understand the error, then ask for help |
| **What you learn** | Very little | How the code works |
| **Best for** | Quick throwaway experiments | Work you need to trust, explain, or reuse |

**Vibe coding** is a term coined by AI researcher Andrej Karpathy in 2025 for describing what you want, accepting whatever the AI produces, and not looking closely at the code.

**AI-assisted coding** treats AI like a tutor or a coding partner. You write, read, test, and decide; AI helps you get there faster.

---

## Why vibe coding is risky in GIS

Code that runs is not the same as code that is correct.

- **Silent errors:** a script can finish with no error and still produce the wrong answer, such as the wrong field, the wrong coordinate system, or the wrong units
- **Results look believable:** a map or a table with wrong numbers looks just like one with right numbers
- **Outdated code:** AI tools often suggest Python 2 or ArcMap-era code that does not work in ArcGIS Pro
- **Made-up functions:** AI tools sometimes invent function or tool names that do not exist, especially for GIS libraries with less code online
- **Exposed secrets:** AI often puts passwords or API keys directly in a script. Pushed to a public repository, anyone can see them

You are responsible for every line of code you use, whether you wrote it or AI did.

---

## What AI is good at

| Task | Example request |
|---|---|
| **Explaining concepts** | "Explain what a variable is, using a GIS example" |
| **Explaining code** | "Explain this code line by line" |
| **Fixing syntax errors and exceptions** | "Here is my code and the full error message. What does the error mean?" |
| **Helping with coding tasks** | "Show me how to loop through a list of file names" |

---

## What AI is not good at

**Logical errors.** A logical error is code that runs without an error message but does the wrong thing. AI cannot see your data or your expected results, so it often cannot tell that anything is wrong.

The fix is always the same: **test the code and check the results.** Compare the output to what you expected, using a small example where you already know the answer.

---

## Writing good prompts

A **prompt** is the instruction you give an AI tool. More detail and context gives better answers.

- **Plan first:** decide what the code should do, what goes in, and what comes out before asking AI to write anything. Every decision you skip, the AI makes for you
- **Be specific about the task:** "Write a function that converts feet to meters" beats "help with units"
- **Explain your skill level:** "I am new to Python" changes how the answer is written
- **Give context:** the software and version you use, such as ArcGIS Pro and Python 3
- **Be specific about the result you want:** the output format, a file name, or an example of the expected output
- **Ask for explanations:** "Explain each line" turns an answer into a lesson
- **Share the full error message:** copy the whole message, not just the last line

---

## Agent skills

An **agent skill** is a file of instructions (`SKILL.md`) that tells an AI tool how to behave for a specific task, such as explaining code at a beginner level or reviewing code without rewriting it. Skills let you reuse a good set of instructions instead of typing them again every time.

To use a skill in a web chat:

1. Open the skill's `SKILL.md` file on GitHub
2. Click **Copy raw file** (top-right of the file view)
3. Start a new chat and paste the skill, followed by "Follow these instructions for this conversation."
4. Send your request, such as a piece of code and a question about it

Many AI tools also let you save instructions in a project or custom assistant, so you do not have to paste them every time. Each tool calls this something different.

Start a new chat, with the skill pasted again, when you switch tasks or when a conversation gets long. Instructions can fade in long conversations.

---

## Good habits

- Ask AI to **explain**, not just to write
- Ask for **small pieces** of code that you can understand and test
- **Run and check** every piece of code before moving on
- **Compare** with official documentation when something looks unfamiliar
- If you cannot explain a line of code, do not use it yet