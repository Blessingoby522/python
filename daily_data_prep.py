# Number of files uploaded (as strings)
file_counts = ["120", "95", "135"]
# Average processing time per file (float)
avg_processing_time = 2.45 # minutes
# System operational status (Boolean)
system_operational = True
# Mapping of data sources to file formats (dictionary)
source_formats = {"API": "JSON", "CSV": "csv", "IoT": "xml"}
file_size = [12.4, 8.9, 15.6, 9.8, 10.2]
# Question: 1
# Convert the list of file counts from strings to integers
converted_file_counts = [] 
for count in file_counts:
    converted_file_counts.append(int(count))
print(converted_file_counts)
# Question: 2
# Convert the systems_operational variable to a boolean data type
system_operational = True
print(bool(system_operational))
# Question 3: Calculate the total number of files processed
total_files_processed = 0
for count in converted_file_counts:
    total_files_processed += count
print(total_files_processed)
# Question 4: Calculate the total processing time for all files, given an average time per file
# Calculate the total processing time for all files, given an average time per file
avg_time_per_file = 2.45
total_files_processing_time = total_files_processed * avg_processing_time
print(round(total_files_processing_time,1))
# Question 5:
# Calculate the average file size from the list of file sizes
file_sizes = [12.4, 8.9, 15.6, 9.8, 10.2]
number = 0
for size in file_sizes:
    number += size
    average_size = number / len(file_sizes)
print(round(average_size,2))
# Question 6:
# Check if the key "API" exists in the data souces dictionary. If it does, print true
data_sources = {"API": "json", "CSV": "csv", "IoT": "xml"}
print ("API" in data_sources)
# Question 7:
# Add a new data source "Cloud" with the format "parquet" to the data
data_sources.update({"Cloud": "parquet"})
print(data_sources)