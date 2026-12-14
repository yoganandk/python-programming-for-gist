# Messages and Errors in Script Tools

---

## Why Tools Need Messages

When a script runs in a terminal, `print()` is how it reports what it is doing. When the same code runs as a script tool, the person running it is looking at a tool dialog in ArcGIS Pro, not a terminal.

Messages are how a tool talks to that person. A good tool reports:

- what it is doing
- what it found
- anything unusual it noticed
- exactly what went wrong, if something failed

ArcPy provides message functions that write to the places ArcGIS Pro users look: the tool's messages, the Geoprocessing history, and the Python window.

---

## The Four Message Functions

| Function | Use it for | Example |
|---|---|---|
| `arcpy.AddMessage()` | Normal progress and results | `Buffered 14 features.` |
| `arcpy.AddWarning()` | Something unusual that does not stop the tool | `No features selected; skipping parks.` |
| `arcpy.AddError()` | A problem that means the tool cannot finish | `Input has an unknown coordinate system.` |
| `arcpy.AddIDMessage()` | A standard ArcGIS message, reused by its ID number | `000012: parks_clip already exists` |

Each function takes a string, so f-strings work well for building messages.

```python
# report the number of features that were processed
arcpy.AddMessage(f"Buffered {count} features.")

# report something unusual, but keep going
arcpy.AddWarning(f"{fc_name} is empty; skipping it.")

# report a problem the tool cannot recover from
arcpy.AddError(f"{fc_name} does not exist.")
```

---

## Writing Useful Messages

A message is only useful if the person reading it knows what to do next.

| Not useful | Useful |
|---|---|
| `Error.` | `Parcels path not found: C:\data\parcel.shp` |
| `Done.` | `Wrote 6 land use types to C:\results\summary.csv` |
| `Warning: problem with data.` | `creeks_noprj has an unknown coordinate system; skipped.` |
| `Processing...` | `Clipping 3 of 5: schools` |

Good messages name the dataset, give the number, and include the path. That way the person running the tool does not have to guess.

---

## AddError Does Not Stop the Tool

`arcpy.AddError()` writes an error message, and that is all it does. The script keeps running after it.

```python
# check that the input exists
if not arcpy.Exists(in_fc):
    # write the error message
    arcpy.AddError(f"Input not found: {in_fc}")

# this line still runs, and fails with a less helpful error
arcpy.analysis.Buffer(in_fc, out_fc, distance)
```

After writing an error, you must stop the tool yourself. One way is to raise `arcpy.ExecuteError`, which marks the tool as failed:

```python
# check that the input exists
if not arcpy.Exists(in_fc):
    # write a clear error message first
    arcpy.AddError(f"Input not found: {in_fc}")
    # then stop the tool
    raise arcpy.ExecuteError
```

Inside a function, `return` is another way to stop early. The rule is the same: **report, then stop.**

---

## Reusing Standard Messages with AddIDMessage

ArcGIS has a library of numbered system messages, the same ones its own tools use. `AddIDMessage()` lets your tool reuse them.

```python
arcpy.AddIDMessage(message_type, message_ID, add_argument1, add_argument2)
```

- `message_type` is `"ERROR"`, `"WARNING"`, or `"INFORMATIVE"`
- `message_ID` is the message number
- the optional arguments fill in placeholders such as `<value>`

For example, message 000012 is `<value> already exists`:

```python
# check whether the output is already there
if arcpy.Exists(out_fc):
    # reuse the standard "already exists" message
    arcpy.AddIDMessage("ERROR", 12, out_fc)
    # stop the tool
    raise arcpy.ExecuteError
```

Message IDs are found by searching the ArcGIS Pro help for the message text. `AddIDMessage()` is useful when a standard message already says what you need. For anything specific to your tool, `AddWarning()` and `AddError()` with your own text are clearer.

---

## When a Geoprocessing Tool Fails

When an ArcPy geoprocessing tool fails, it raises `arcpy.ExecuteError`. The tool's own error messages are available with `arcpy.GetMessages()`.

`GetMessages()` takes a severity number:

| Severity | Returns |
|---|---|
| `0` | All messages |
| `1` | Warnings |
| `2` | Errors |

A `try`/`except` block catches the failure and passes the tool's errors on to the person running your tool:

```python
try:
    # run the geoprocessing tool
    arcpy.analysis.Buffer(in_fc, out_fc, distance)
    # report success
    arcpy.AddMessage(f"Created {out_fc}")

except arcpy.ExecuteError:
    # a geoprocessing tool failed; pass on its error messages
    arcpy.AddError(arcpy.GetMessages(2))

except Exception as e:
    # anything else went wrong, such as a Python error
    arcpy.AddError(f"Unexpected error: {e}")
```

The order of the `except` blocks matters. The specific `arcpy.ExecuteError` comes first, and the general `Exception` comes last as a catch-all.

---

## Check Inputs Before Running Tools

Many errors can be caught before any geoprocessing tool runs. Checking inputs first gives clearer messages than letting a tool fail partway through.

| Check | How | Typical response |
|---|---|---|
| Does the input exist? | `arcpy.Exists(in_fc)` | Error, stop |
| Does it have features? | `int(arcpy.management.GetCount(in_fc)[0])` | Warning or error |
| Is the coordinate system known? | `arcpy.Describe(in_fc).spatialReference.name` is `"Unknown"` | Warning, skip |
| Is it the right geometry type? | `arcpy.Describe(in_fc).shapeType` | Error, stop |
| Does the output already exist? | `arcpy.Exists(out_fc)` | Error or overwrite, by design |

```python
# describe the input once and reuse the result
desc = arcpy.Describe(in_fc)

# a tool that needs polygons should refuse other geometry types
if desc.shapeType != "Polygon":
    arcpy.AddError(f"{in_fc} is {desc.shapeType}, not Polygon.")
    raise arcpy.ExecuteError

# data with no coordinate system cannot be projected or measured safely
if desc.spatialReference.name == "Unknown":
    arcpy.AddWarning(f"{in_fc} has an unknown coordinate system.")
```

Whether a problem is a warning or an error is a design decision. It belongs in the tool's requirements, written before the code.

---

## Testing with Edge Cases

A tool that works on clean data has only been half tested. Edge cases are inputs at the boundaries of what the tool expects, and they are where message and error handling get exercised.

| Test input | Expected result | Actual result |
|---|---|---|
| Normal input | Output created, progress messages | |
| Misspelled input path | Error naming the missing path; tool stops | |
| Layer with no features | Warning or error, as the requirements say | |
| Layer with an unknown coordinate system | Warning; layer skipped | |
| Points given to a polygon tool | Error naming the wrong geometry type | |
| Output that already exists | Error or overwrite, as the requirements say | |

Run each test from the tool dialog and read the messages as a user would. If a message does not tell you what went wrong and what to do about it, rewrite the message.

---

## Summary

- Script tools report to the user with `AddMessage()`, `AddWarning()`, `AddError()`, and `AddIDMessage()`.
- Useful messages name the dataset, the number, and the path.
- `AddError()` does not stop the tool; report the error, then stop it yourself.
- `arcpy.ExecuteError` signals a failed geoprocessing tool, and `GetMessages(2)` returns its errors.
- Checking inputs before running tools gives clearer errors than letting a tool fail.
- Edge-case tests are how you find out whether your messages actually help.