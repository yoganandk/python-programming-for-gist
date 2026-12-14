# Getting Data from APIs

---

## Why Get Data from an API

Most GIS projects start with downloading data: clicking through a website, choosing options, saving a file, and unzipping it. That works once. It does not work when the same data is needed for a different area, a different date range, or every week.

An **API** (Application Programming Interface) lets a script ask a server for data directly. The script sends a request, and the server sends back data in a structured format the script can read.

Many data providers that GIS work depends on offer APIs, including federal agencies, cities with open data portals, and imagery catalogs. A script that uses an API can get fresh data for any area it is given, which is what makes a tool reusable.

---

## How a Web API Request Works

A web API request is a URL, the same kind of address you type into a browser.

```
https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&minmagnitude=4
```

| Part | Example | Meaning |
|---|---|---|
| Base URL | `https://earthquake.usgs.gov/fdsnws/event/1/` | The service |
| Endpoint | `query` | What you are asking the service to do |
| `?` | | Marks the start of the parameters |
| Parameters | `format=geojson`, `minmagnitude=4` | Your options, as `name=value` pairs |
| `&` | | Separates one parameter from the next |

Paste that URL into a browser and the server returns data instead of a web page. A script does the same thing, without the browser.

Each API has documentation that lists its endpoints and parameters. Reading that documentation is the first step with any new API.

---

## Reading the API Documentation

The parameters an API accepts are not something you guess. They are listed in the API's documentation, usually as a table. The USGS earthquake service documents each parameter with its name, type, default, and description:

| Parameter | Type | Default | Description |
|---|---|---|---|
| `starttime` | String | NOW - 30 days | Events on or after this time, in ISO 8601 format (UTC unless a timezone is given) |
| `minmagnitude` | Decimal | null | Events larger than this magnitude |
| `limit` | Integer [1, 20000] | null | Maximum number of events to return |

Each column answers a question you need answered before writing the request:

- **Name:** the exact spelling to use as the dictionary key. `minmagnitude` works; `min_magnitude` does not.
- **Type:** what kind of value to pass. A date passed in the wrong format is a common cause of a `400` error.
- **Default:** what happens if you leave the parameter out. Leaving out `starttime` here does not mean "all time"; it means the last 30 days.
- **Range:** the values the server accepts. Asking for more than the maximum is refused, not trimmed.

Look for which parameters are **required** and which are **optional**. Many APIs need only one or two required parameters, and the rest narrow the results.

A practical way to work with a new API:

1. Find the documentation page and the list of parameters.
2. Build the smallest request that works, using only the required parameters, and test it in a browser.
3. Add one parameter at a time, checking the result after each.
4. Copy the working parameters into a Python dictionary.

When a request fails, compare each parameter against the documentation before changing the code. The answer is usually a misspelled name, a value in the wrong format, or a value outside the allowed range.

---

## The requests Package

`requests` is the most widely used Python package for working with web APIs. It is already installed in the default ArcGIS Pro Python environment.

```python
import requests

# the base URL and endpoint of the service
url = "https://earthquake.usgs.gov/fdsnws/event/1/query"

# the parameters, as a dictionary instead of typed into the URL
params = {
    "format": "geojson",
    "starttime": "2025-01-01",
    "endtime": "2025-12-31",
    "minmagnitude": 2.5,
    "minlatitude": 25.8,
    "maxlatitude": 36.5,
    "minlongitude": -106.6,
    "maxlongitude": -93.5,
}

# send the request; wait at most 30 seconds for an answer
response = requests.get(url, params=params, timeout=30)
```

Passing the parameters as a dictionary lets `requests` build the URL. That avoids typos and handles spaces and special characters correctly. The parameters also become easy to change, which matters when the code becomes a tool.

The `timeout` argument stops the script from waiting forever if the server does not answer.

---

## Checking the Response

A response has a **status code** that says whether the request worked.

| Status code | Meaning |
|---|---|
| `200` | OK: the data is in the response |
| `400` | Bad request: a parameter is wrong or out of range |
| `401` / `403` | Not authorized: a missing or invalid API key |
| `404` | Not found: the URL is wrong |
| `429` | Too many requests: slow down |
| `500`-`599` | A problem on the server's side |

Always check the status before using the data.

```python
# print the status code and the full URL that requests built
print(response.status_code)
print(response.url)

# raise an error if the status code is not a success
response.raise_for_status()
```

Printing `response.url` is a useful debugging step. Paste it into a browser to see exactly what the server returned.

---

## Reading JSON

Most web APIs return **JSON** (JavaScript Object Notation). JSON is made of the same structures you already know from Python:

| JSON | Python |
|---|---|
| object `{ }` | dictionary |
| array `[ ]` | list |
| string, number | `str`, `int`, `float` |
| `true` / `false` / `null` | `True` / `False` / `None` |

The `.json()` method turns the response into Python dictionaries and lists.

```python
# convert the JSON response into Python objects
data = response.json()

# look at the top-level keys first
print(data.keys())
```

The USGS earthquake service returns **GeoJSON**, a JSON format for geographic features. Its top level holds a `metadata` dictionary and a `features` list. Each feature has `properties` (the attributes) and `geometry` (the location).

```python
# the list of earthquakes
features = data["features"]
print(len(features))

# explore one feature before writing a loop
first = features[0]
print(first["properties"]["mag"])
print(first["properties"]["place"])
print(first["geometry"]["coordinates"])
```

Explore a new response one level at a time: the top-level keys, then one item, then one value. Writing the loop comes after you know the structure.

Note that GeoJSON coordinates are in the order **longitude, latitude**, then depth for earthquakes. That is x then y, the opposite of how coordinates are usually said out loud.

---

## Saving the Raw Response

Saving the response exactly as it arrived is good practice. It records what the server sent on that day, and you can explore it again without sending another request.

```python
import json

# save the raw response to a file
with open("earthquakes_raw.json", "w") as f:
    json.dump(data, f, indent=2)
```

The `json` module is part of the Python standard library. `json.dump()` writes Python objects to a JSON file, and `json.load()` reads them back.

---

## From JSON to a CSV

Once the structure is known, a loop pulls out the values you need and writes them as rows. A CSV with coordinate columns can then become a feature class.

```python
import csv
from datetime import datetime, timezone

# the CSV fields, in order
fields = ["event_id", "mag", "place", "date_utc", "lon", "lat"]

with open("earthquakes.csv", "w", newline="") as f:
    # create a writer that writes dictionaries as rows
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()

    # one row per earthquake
    for feature in features:
        # shorter names for the two parts of the feature
        props = feature["properties"]
        lon, lat, depth = feature["geometry"]["coordinates"]

        # the time is milliseconds since 1970-01-01 (UTC)
        seconds = props["time"] / 1000
        when = datetime.fromtimestamp(seconds, tz=timezone.utc)

        # write the values this project needs
        writer.writerow({
            "event_id": feature["id"],
            "mag": props["mag"],
            "place": props["place"],
            "date_utc": when.strftime("%Y-%m-%d"),
            "lon": lon,
            "lat": lat,
        })
```

The CSV can then be converted to points with a geoprocessing tool:

```python
import arcpy

# create points from the lon/lat columns, in WGS84 (WKID 4326)
arcpy.management.XYTableToPoint(
    "earthquakes.csv",
    r"C:\workspace\outputs\quakes.gdb\earthquakes",
    "lon",
    "lat",
    coordinate_system=arcpy.SpatialReference(4326),
)
```

Coordinates from web APIs are almost always WGS84 longitude and latitude. Project them to the coordinate system of the rest of your data before measuring distances or areas.

---

## When the Request Fails

A script that uses an API depends on a network and a server it does not control. Requests fail more often than geoprocessing tools do, so plan for it.

```python
try:
    # send the request and check the status
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

except requests.exceptions.Timeout:
    # the server did not answer in time
    print("The request timed out. Try again later.")

except requests.exceptions.HTTPError:
    # the server answered with an error status code
    print(f"Request failed with status {response.status_code}")
    print(response.text[:500])

except requests.exceptions.RequestException as e:
    # any other problem, such as no internet connection
    print(f"Request failed: {e}")
```

Printing the first part of `response.text` shows the server's own error message, which often names the bad parameter.

A successful request can still return nothing useful. Check for an empty result before going on:

```python
# a valid request for a quiet area can return zero features
if len(data["features"]) == 0:
    print("No earthquakes matched the request.")
```

Some workflows also need a **fallback**: if the request fails, use a local copy of the data and report that the local copy was used. Whether a failed request should stop the script or fall back is a design decision for the requirements.

---

## API Keys and Limits

Many APIs ask you to register for an **API key**, a string that identifies you. The key is sent as one of the parameters.

- **Never commit an API key to a repository.** Anyone who can see the repository can use the key. Keep it in a file listed in `.gitignore`, or in an environment variable, and read it from there.
- **Respect limits.** Most APIs cap how many results one request returns and how many requests you can send in a period. The USGS earthquake service, for example, refuses requests for more than 20,000 events.
- **Narrow the request.** Ask for a smaller area, a shorter date range, or fewer fields instead of downloading everything and filtering afterward.
- **Do not repeat requests in a loop without need.** Save the response and reuse it while developing.

---

## Summary

- An API lets a script request data from a server with a URL and parameters.
- `requests.get()` sends the request; a parameters dictionary builds the URL for you.
- Check the status code before using the data, and set a timeout.
- `.json()` turns a JSON response into Python dictionaries and lists; explore it one level at a time.
- Save the raw response, then write the values you need to a CSV and convert it to features.
- Plan for failure: timeouts, error status codes, empty results, and a fallback when the workflow needs one.
- Keep API keys out of repositories, and respect the API's limits.