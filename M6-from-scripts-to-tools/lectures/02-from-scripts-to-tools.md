# From Scripts to Tools

---

## Why Turn a Script into a Tool

A standalone script works well for the person who wrote it. To run it on different data, though, someone has to open the code, find the right variables, and edit them. Every edit is a chance to break something, and most ArcGIS Pro users will never open a `.py` file.

A **script tool** wraps the same script in a standard geoprocessing dialog. The user picks inputs from drop-down lists and browse buttons, and ArcGIS Pro checks the inputs before the script runs. The tool also gets everything other geoprocessing tools get:

- a dialog that looks and behaves like any other tool
- input checking, such as whether a path exists or a number is valid
- messages in the tool's details and in the Geoprocessing history
- the ability to be used in other scripts, models, and batch runs

The goal is a tool that runs on new data **without anyone editing the code.**

---

## Script Tools and Toolboxes

A script tool lives in a **toolbox**. In ArcGIS Pro, a toolbox is an `.atbx` file. Each script tool in it stores the tool's name, its parameters, and a reference to the Python script that runs when the tool runs.

| Part | Where it lives | What it holds |
|---|---|---|
| Toolbox | `.atbx` file | One or more tools |
| Script tool | Inside the toolbox | Name, label, parameters, link to the script |
| Script | `.py` file | The code that does the work |

Keeping the script as a separate `.py` file means it stays in version control like any other code, and it can still be read, edited, and run on its own.

ArcGIS Pro also supports **Python toolboxes** (`.pyt` files), where the tool's dialog is defined in Python code too. They are worth knowing about, but script tools in an `.atbx` toolbox are simpler to start with.

---

## Step 1: A Script with a Settings Block

A script that will become a tool should already be organized: inputs in one place at the top, the work done in functions, and a `main()` function that runs everything.

```python
import os
import arcpy

# ---- settings: the only lines a user should need to change ----
in_fc = r"C:\workspace\data\city.gdb\schools"
out_workspace = r"C:\workspace\outputs\results.gdb"
distance = "500 Feet"


def build_output_name(in_fc, distance):
    """Return an output name such as schools_buffer_500."""
    # the input's name without its path
    base = arcpy.Describe(in_fc).baseName
    # the number from a distance such as "500 Feet"
    number = distance.split()[0]
    return f"{base}_buffer_{number}"


def main(in_fc, out_workspace, distance):
    """Buffer the input and report how many features were created."""
    # build the full output path
    out_name = build_output_name(in_fc, distance)
    out_fc = os.path.join(out_workspace, out_name)

    # run the buffer
    arcpy.analysis.Buffer(in_fc, out_fc, distance)

    # count the output features and report the result
    count = int(arcpy.management.GetCount(out_fc)[0])
    print(f"Created {out_fc} with {count} features.")
    return out_fc


# run the script
main(in_fc, out_workspace, distance)
```

The settings block is the key. Everything a user might want to change is in three variables. In the tool version, those three variables are exactly what become the tool's parameters.

---

## Step 2: The `__main__` Guard

Every Python file has a built-in variable called `__name__`.

| How the file is used | Value of `__name__` |
|---|---|
| Run directly (from a terminal, VS Code, or a script tool) | `"__main__"` |
| Imported into another file with `import` | The module's name, such as `"buffer_tool"` |

The **`__main__` guard** uses this to run code only when the file is run directly:

```python
if __name__ == "__main__":
    # these lines run only when the file is run directly
    in_fc = r"C:\workspace\data\city.gdb\schools"
    out_workspace = r"C:\workspace\outputs\results.gdb"
    distance = "500 Feet"

    main(in_fc, out_workspace, distance)
```

Without the guard, importing the file to reuse `build_output_name()` in another script would also run the whole buffer. With the guard, importing the file only defines the functions.

The guard also gives the script one clear starting point. That starting point is the only part that changes when the script becomes a tool.

---

## Step 3: Reading Parameters

A script tool passes the values from its dialog to the script as **parameters**. The script reads them with `arcpy.GetParameterAsText()`, using the parameter's position, starting at 0.

```python
if __name__ == "__main__":
    # read the values the user entered in the tool dialog
    in_fc = arcpy.GetParameterAsText(0)
    out_workspace = arcpy.GetParameterAsText(1)
    distance = arcpy.GetParameterAsText(2)

    # run the same main() as before
    main(in_fc, out_workspace, distance)
```

The functions do not change at all. Only the lines that supply the inputs change: hard-coded values become parameter reads.

| Function | Returns | Use it when |
|---|---|---|
| `arcpy.GetParameterAsText(index)` | The value as a string | Paths, names, linear units, most inputs |
| `arcpy.GetParameter(index)` | The value as an object | You need a number, a Boolean, or an object such as a spatial reference |

`GetParameterAsText()` always returns a string. A number entered as `10` comes back as `"10"`, and a checkbox comes back as `"true"` or `"false"`. Convert these before using them, or read them with `GetParameter()` instead.

An optional parameter the user leaves empty comes back as an empty string, `""`.

---

## Reporting from a Tool

When the script runs as a tool, the user sees the tool's messages, not a terminal. Tool code reports with `arcpy.AddMessage()` instead of `print()`:

```python
# report the result in the tool's messages
arcpy.AddMessage(f"Created {out_fc} with {count} features.")
```

`AddWarning()` and `AddError()` work the same way for warnings and errors.

---

## Creating the Script Tool

In ArcGIS Pro, in the **Catalog** pane:

1. Right-click the toolbox (or create one with **New > Toolbox**), then choose **New > Script**.
2. On the **General** page, set:
   - **Name:** no spaces, such as `BufferAndCount`. Scripts and models use this name.
   - **Label:** the name people see, such as `Buffer and Count`.
   - **Description:** one or two sentences on what the tool does.
3. On the **Parameters** page, add one row per parameter, in the same order as the `GetParameterAsText()` indexes in the script.
4. On the **Execution** page, choose the script file.
5. Click **OK**, then open the tool from the Catalog pane and run it.

The parameter order on the Parameters page must match the indexes in the script. Parameter 0 in the dialog is `GetParameterAsText(0)` in the code.

---

## Setting Up Parameters

Each parameter row has several properties:

| Property | What it controls | Example |
|---|---|---|
| **Label** | The text shown in the dialog | `Input Features` |
| **Name** | The name used by scripts and models | `in_features` |
| **Data Type** | What kind of value is accepted, and what control the dialog shows | Feature Layer |
| **Type** | Required, Optional, or Derived | Required |
| **Direction** | Input or Output | Input |
| **Filter** | Limits the accepted values | Polygon features only |
| **Default** | A value filled in when the dialog opens | `500 Feet` |
| **Dependency** | Links this parameter to another one | A field list that depends on the input layer |

Choosing the right **data type** does most of the input checking for you:

| Data type | Dialog shows | Use for |
|---|---|---|
| Feature Layer | Drop-down of map layers, plus browse | Input features (accepts layers and feature classes) |
| Feature Class | Browse button | Output features, or inputs that must be on disk |
| Workspace | Browse to a folder or geodatabase | Where outputs are written |
| Folder | Browse to a folder | Folder inputs or outputs |
| File | Browse to a file | A CSV or other file |
| Field | Drop-down of fields | A field from another parameter's input |
| Linear Unit | A number box and a unit list | Distances, such as `500 Feet` |
| String | A text box | Names and keywords |
| Long / Double | A number box | Whole numbers / decimal numbers |
| Boolean | A checkbox | On/off options |
| Spatial Reference | Coordinate system picker | A target coordinate system |

For the example tool:

| Index | Label | Data type | Type | Direction |
|---|---|---|---|---|
| 0 | Input Features | Feature Layer | Required | Input |
| 1 | Output Workspace | Workspace | Required | Input |
| 2 | Buffer Distance | Linear Unit | Required | Input |
| 3 | Output Features | Feature Class | Derived | Output |

---

## Derived Outputs

The example tool builds its own output name, so the user never types it. A **Derived** output parameter reports that output back to ArcGIS Pro, so it can be added to the map and passed on to other tools in a model.

The script sets a derived parameter with `arcpy.SetParameterAsText()`:

```python
if __name__ == "__main__":
    # read the inputs
    in_fc = arcpy.GetParameterAsText(0)
    out_workspace = arcpy.GetParameterAsText(1)
    distance = arcpy.GetParameterAsText(2)

    # run the work and keep the path it returns
    out_fc = main(in_fc, out_workspace, distance)

    # report the output path back to the tool
    arcpy.SetParameterAsText(3, out_fc)
```

This is one reason `main()` returns the output path instead of only printing it.

---

## The Finished Tool Script

```python
import os
import arcpy


def build_output_name(in_fc, distance):
    """Return an output name such as schools_buffer_500."""
    # the input's name without its path
    base = arcpy.Describe(in_fc).baseName
    # the number from a distance such as "500 Feet"
    number = distance.split()[0]
    return f"{base}_buffer_{number}"


def main(in_fc, out_workspace, distance):
    """Buffer the input and report how many features were created."""
    # build the full output path
    out_name = build_output_name(in_fc, distance)
    out_fc = os.path.join(out_workspace, out_name)

    # run the buffer
    arcpy.analysis.Buffer(in_fc, out_fc, distance)

    # count the output features and report the result
    count = int(arcpy.management.GetCount(out_fc)[0])
    arcpy.AddMessage(f"Created {out_fc} with {count} features.")
    return out_fc


if __name__ == "__main__":
    # read the values the user entered in the tool dialog
    in_fc = arcpy.GetParameterAsText(0)
    out_workspace = arcpy.GetParameterAsText(1)
    distance = arcpy.GetParameterAsText(2)

    # run the work and report the output back to the tool
    out_fc = main(in_fc, out_workspace, distance)
    arcpy.SetParameterAsText(3, out_fc)
```

Compared with the original script, three things changed:

1. The settings block became parameter reads under the `__main__` guard.
2. `print()` became `arcpy.AddMessage()`.
3. The output path is returned and reported with `SetParameterAsText()`.

The functions that do the work did not change.

---

## Keeping the Script and Toolbox Together

A script tool stores a path to its script. If the toolbox and the script are moved apart, the tool can no longer find its script.

- Keep the toolbox and its scripts in the same project folder or repository.
- Store the script path as a **relative path**, so the toolbox still works when the whole folder is copied to another computer.
- Keep the script in the repository, not embedded in the toolbox, so changes to it are tracked in version control.

A good test: copy the whole folder to a different location, open the toolbox, and run the tool. If it cannot find the script, the path is not relative.

---

## Testing the Tool

Test the tool the way a user will run it: from the dialog.

- **Run it on the data the script was built for.** The result should match the standalone script.
- **Run it on different data.** If it only works on the original data, something is still hard-coded.
- **Read the messages.** They should say what the tool did, with numbers and paths.
- **Try bad inputs.** Leave out a required value, pick a layer of the wrong geometry type, or choose an output that already exists.
- **Rerun from the Geoprocessing history.** Every run is recorded there with its parameters, which makes it easy to repeat a run after fixing the script.

Because the tool reads its script each time it runs, saving a change to the `.py` file and running the tool again is enough. There is no need to rebuild the tool after editing the code. Changes to the parameters, however, are made in the tool's properties.

---

## Summary

- A script tool puts a standard geoprocessing dialog in front of a Python script, so it runs on new data without code edits.
- A well-organized script, with a settings block, functions, and `main()`, converts to a tool with very few changes.
- The `__main__` guard separates the work (functions) from how the inputs are supplied.
- `GetParameterAsText()` reads dialog values by position, starting at 0; the order must match the Parameters page.
- Data types, filters, and dependencies do much of the input checking for you.
- `AddMessage()` replaces `print()`, and `SetParameterAsText()` reports derived outputs.
- Keep the toolbox and scripts together, with relative paths, and test the tool from its dialog.