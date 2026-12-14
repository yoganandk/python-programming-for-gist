# SDLC and Algorithms

Most scripts that fail do not fail because of a typo. They fail because the person writing them was not clear about what the script should do, what it receives, or what should happen when something goes wrong.

Planning answers those questions before any code exists. A few minutes spent on a plan saves hours of rewriting code that solves the wrong problem.

This lecture covers two ideas that support planning:

- **The Software Development Life Cycle (SDLC):** the stages a piece of software moves through, from idea to maintenance
- **Algorithms:** step-by-step solutions to a problem, written out before they become code

---

## The Software Development Life Cycle

The SDLC is a framework for building software in deliberate stages. Different organizations name and split the stages differently, but most versions include the same core ideas.

| Stage | Question it answers | GIS example |
|---|---|---|
| **Requirements** | What must the software do? | The tool must accept any polygon feature class and report the area in acres. |
| **Design** | How will it do it? | Steps, functions, inputs, outputs, and where the outputs are saved. |
| **Implementation** | Writing the code | The Python script itself. |
| **Testing** | Does it work, including when inputs are bad? | Run it on a layer with no features, or with an unknown coordinate system. |
| **Deployment** | How do others get and run it? | Share it as a script tool in a toolbox, with a README. |
| **Maintenance** | How does it change over time? | Fix bugs, update it for a new software version, add a parameter. |

Maintenance is usually the longest stage. Software that people use keeps changing long after the first version is finished.

---

## Waterfall and Iterative Approaches

There are two broad ways to move through the stages.

**Waterfall:** finish each stage completely before starting the next. Requirements are fixed early, and the software is tested near the end. This works when requirements are well known and unlikely to change.

**Iterative (including Agile):** move through all the stages in small cycles. Build a small working piece, test it, get feedback, then add the next piece. This works when requirements are uncertain or likely to change, which is true of most projects.

Most GIS scripting is iterative in practice. You get one dataset working, then a second, then you add error handling, then you turn the script into a tool.

---

## The SDLC at the Scale of One Script

The SDLC was developed for large software projects with teams of people. A single GIS script does not need formal documents for every stage, but it still passes through every stage.

| Stage | Lightweight version for one script |
|---|---|
| Requirements | A short list in the README |
| Design | Pseudocode and a list of functions |
| Implementation | The script |
| Testing | A small table of test inputs with expected and actual results |
| Deployment | A toolbox, a README, and a repository |
| Maintenance | Commits and issues on GitHub |

Skipping a stage does not remove it. It only means that stage happens later, usually as a bug.

---

## Writing Requirements

A requirement is a statement of what the software must do, written so that you can check whether it is met. Good requirements are specific and testable.

| Vague | Testable |
|---|---|
| The tool should handle bad data. | If the input has an unknown coordinate system, the tool skips it and writes a warning. |
| The tool should be fast. | The tool finishes on a county-sized dataset in under one minute. |
| The output should be organized. | All outputs are saved in one feature dataset in the target coordinate system. |

For a script or tool, requirements usually cover:

- **Inputs:** what the user provides, and in what format
- **Outputs:** what the tool creates, and where
- **Rules:** the logic the tool applies
- **Assumptions:** what the tool expects to be true about its inputs
- **Failure behavior:** what happens when an input is missing, empty, or wrong

Failure behavior is the requirement most often left out.

---

## What Is an Algorithm

An algorithm is a finite, ordered set of unambiguous steps that takes an input and produces an output.

You already use algorithms outside of programming. A recipe, driving directions, and the steps for setting up a new phone are all algorithms written for people.

An algorithm for a computer has a few properties:

- **Finite:** it ends
- **Ordered:** the steps happen in a defined sequence
- **Unambiguous:** each step means one thing
- **Input and output:** it starts with something and produces something

An algorithm is not tied to a language. The same algorithm can be written in Python, in another language, or in plain English. Writing it in plain English first separates two problems: figuring out the logic, and figuring out the syntax.

---

## Writing Pseudocode

Pseudocode is an algorithm written in structured plain language. It looks a bit like code, but it has no fixed syntax and it does not run.

A few conventions make pseudocode easy to turn into code:

- One action per line
- Indentation to show what belongs inside a loop or a decision
- Words such as **FOR EACH**, **IF**, **ELSE**, and **RETURN** for structure
- Names for inputs and outputs that will become variable names

**Example problem:** for each land use type, report the total area of parcels that fall within a set distance of a creek.

```
INPUTS: parcels feature class, creeks feature class, distance, output CSV path

IF parcels or creeks does not exist
    report an error and stop

buffer the creeks by the distance
select parcels that intersect the buffer

IF no parcels are selected
    report a warning and stop

create an empty dictionary for area by land use
FOR EACH selected parcel
    get its land use and area
    add the area to that land use's total in the dictionary

write each land use and total area to the output CSV
report how many land use types were written
```

Notice that the pseudocode already includes the failure behavior: a missing input and an empty selection. Those are decided while planning, not discovered after the script crashes.

---

## From Pseudocode to Code

Pseudocode becomes code in small steps.

1. Paste the pseudocode into the script as comments.
2. Group related lines into functions, and give each function a clear name.
3. Fill in the code for one function at a time, and test it before moving on.

Groups of pseudocode lines often map directly to functions.

| Pseudocode block | Function |
|---|---|
| Check that inputs exist | `check_inputs()` |
| Buffer and select | `select_near_creeks()` |
| Total area by land use | `sum_area_by_land_use()` |
| Write the CSV | `write_report()` |

The comments that started as pseudocode often stay in the finished script, where they explain what each part does.

---

## Testing Is Part of the Plan

Tests are easiest to design at the same time as the requirements. Each requirement suggests at least one test.

A simple test table is enough for a script or tool:

| Test input | Expected result | Actual result |
|---|---|---|
| Normal parcels and creeks | CSV with one row per land use type | |
| Distance so small that nothing is selected | Warning, no CSV | |
| Creeks path misspelled | Error message naming the missing input | |
| Parcels with an unknown coordinate system | Warning, layer skipped | |

The **Actual result** column is filled in after running the code. A difference between expected and actual is either a bug in the code or a gap in the requirements.

Good tests include **edge cases:** inputs at the boundaries of what the tool expects, such as an empty layer, a single feature, a missing coordinate system, or a path with spaces.

---

## How AI Changes the Picture

AI coding assistants can write the implementation stage very quickly. That changes where your effort matters most, but it does not remove any stage.

| Stage | What AI does well | What stays your job |
|---|---|---|
| Requirements | Suggests requirements you forgot | Deciding what the tool must actually do |
| Design | Proposes a structure | Choosing a design you understand and can maintain |
| Implementation | Writes code fast | Reading and understanding every line |
| Testing | Suggests edge cases | Running the tests and judging the results |
| Maintenance | Explains errors | Deciding whether a fix is correct |

A few things to keep in mind:

- **Requirements and pseudocode make better prompts.** An AI assistant given a clear plan produces better code than one given a vague request.
- **AI fills gaps with guesses.** If your requirements do not say what happens with an empty selection, the AI will decide for you, often by ignoring it.
- **AI code can look right and still be wrong.** Code that runs without errors can still produce the wrong answer. Your test table is how you find out.
- **You are responsible for the result.** The author of the tool is the person who shares it, not the assistant that wrote the code.

When writing code is fast, planning and testing become a larger share of the work, and a larger share of the value you add.

---

## Summary

- The SDLC describes the stages software moves through: requirements, design, implementation, testing, deployment, and maintenance.
- Even a single script passes through every stage, in a lightweight form.
- Good requirements are specific and testable, and they include failure behavior.
- An algorithm is a finite, ordered, unambiguous set of steps; pseudocode writes it in plain language before it becomes code.
- Tests are planned alongside requirements and recorded in a simple table.
- AI speeds up implementation, which makes planning and testing more important, not less.