"""Create GSI proximity zones and print a feature count summary.

Purpose: Create proximity zones for green stormwater infrastructure (GSI)
siting. Buffer each dataset listed in the settings block by its own
distance, write the zones to an output folder, and print a summary of the
feature counts.
Author: Yoga Korgaonkar

To run: select the arcgispro-py3 interpreter, then click Run Python File.
To save evidence: copy the printed summary from the terminal into a text
file named proximity_zones_summary.txt, then commit the text file.
"""

# Import modules
import os
import arcpy

# =====================================================================
# SETTINGS: edit only this block between runs
# =====================================================================

# Path to the working folder you created in course-data-setup.ipynb
# Output folder will be created in this folder
working_folder = r"C:\workspace\gist"

# Your initials, added to every output name
initials = "yk"  # TODO: Update this to your initials

# Dictionary of the datasets to buffer (keys) and the buffer distance for
# each (values). Each distance is a number, a space, and a unit keyword,
# such as Feet or Meters. Buffer does not raise an error for a misspelled
# unit. It uses the linear unit of the input data instead
buffer_distances = {
    "creeks.shp": "100 Feet",  # Riparian buffer along creeks
    "schools.shp": "500 Feet",  # Education co-benefit near schools
    "parks.shp": "250 Feet",  # Connection to existing green space
}

# =====================================================================
# END OF SETTINGS: do not edit below this line between runs
# =====================================================================


# Function build_output_name
def build_output_name(dataset_name, user_initials):
    """Return an output name, such as "creeks_zone_yk.shp"."""
    # Remove the extension
    base_name = dataset_name.replace(".shp", "")
    # Suffix the base_name with initials and extension
    new_name = f"{base_name}_zone_{user_initials}.shp"
    # Return the new name
    return new_name


# Function buffer_and_count
def buffer_and_count(input_path, output_name, distance):
    """Buffer a dataset and return the number of features in the output.

    Args:
        input_path: Full path to the dataset to buffer.
        output_name: Name of the output, written to the workspace.
        distance: Buffer distance as a linear unit, such as "100 Feet".

    Returns:
        The number of features in the output, as an integer.
    """
    # Execute the Buffer tool
    buffer_result = arcpy.analysis.Buffer(input_path, output_name, distance)

    # Print Geoprocessing Messages
    print(buffer_result.getMessages())

    # Execute the GetCount tool using the output of the Buffer tool
    count_result = arcpy.management.GetCount(buffer_result[0])

    # GetCount returns the count as a string, so convert it with int()
    feature_count = int(count_result[0])

    # Return the feature count
    return feature_count


# Function main
def main(working_folder, initials, buffer_distances):
    """Buffer each dataset, count the features, and print a summary.

    Args:
        working_folder: Path to the working folder with austin_data.
        initials: Initials added to every output name.
        buffer_distances: Dictionary of dataset names (keys) and buffer
            distances (values), such as {"creeks.shp": "100 Feet"}.
    """
    # Build the path to the austin_data folder
    data_folder = os.path.join(working_folder, "austin_data")

    # Build the path to the shapefiles folder inside austin_data
    shapefile_folder = os.path.join(data_folder, "shapefiles")

    # Folder to store all created output: outputs\m3\proximity_zones
    output_folder = os.path.join(
        working_folder, "outputs", "m3", "proximity_zones"
    )

    # Create the output folder if it does not exist yet
    os.makedirs(output_folder, exist_ok=True)

    # Set the workspace to the output folder, so an output given as a name
    # is written there
    arcpy.env.workspace = output_folder
    # Allow tools to replace outputs from an earlier run
    arcpy.env.overwriteOutput = True

    # Print the settings for this run
    print("==================================================")
    print("GSI proximity zones: settings for this run")
    print(f"Initials: {initials}")
    print(f"Input folder: {shapefile_folder}")
    print(f"Output folder: {arcpy.env.workspace}")
    # len() of a dictionary returns the number of keys
    print(f"Datasets to buffer: {len(buffer_distances)}")
    print("==================================================")

    # Empty dictionary will store the feature count of each zone dataset
    feature_counts = {}

    # Empty list will store the names of any datasets that were not found
    missing_datasets = []

    # Variable will store the total number of features in all zones
    total_features = 0

    # Buffer each dataset by its distance from the settings block
    print("Creating proximity zones:")

    # Run a for loop on the buffer_distances dictionary
    for dataset_name, distance in buffer_distances.items():
        # Create the input_path
        input_path = os.path.join(shapefile_folder, dataset_name)

        # Check if the input_path exists
        if arcpy.Exists(input_path):
            # If input_path exists, call the function build_output_name
            output_name = build_output_name(dataset_name, initials)

            # Call the function buffer_and_count, which returns the number
            # of features in the output
            feature_count = buffer_and_count(
                input_path, output_name, distance
            )

            # Add the feature_count to the dictionary
            feature_counts[dataset_name] = feature_count

            # Update the total feature count
            total_features += feature_count

            # Print the dataset, its buffer distance, and its output name
            print(f"\t{dataset_name}: buffered {distance} -> {output_name}")
        else:
            # If the input_path does not exist, append the dataset name to
            # the missing_datasets list
            missing_datasets.append(dataset_name)

            # Print the dataset name and that it was skipped
            print(f"\t{dataset_name}: not found, skipped")

    # Print the summary
    print("==================================================")
    print("GSI proximity zones: summary")

    # len() of a dictionary returns the number of keys
    print(f"Datasets buffered: {len(feature_counts)}")

    # Loop over the feature_counts dictionary to print each dataset's count
    # and buffer distance
    for dataset_name, feature_count in feature_counts.items():
        # Look up the buffer distance for this dataset in buffer_distances
        distance = buffer_distances[dataset_name]
        print(f"\t{dataset_name}: {feature_count} features, {distance}")
    # Print the total number of features in all zones
    print(f"Total features in all zones: {total_features}")

    # Print the skipped datasets, or "none" if the list is empty
    if len(missing_datasets) > 0:
        print(f"Datasets skipped (not found): {missing_datasets}")
    else:
        print("Datasets skipped (not found): none")
    print("==================================================")


# Call main() with the settings from the top of the script. Python runs
# the function only when this line runs, after all functions are defined
main(working_folder, initials, buffer_distances)