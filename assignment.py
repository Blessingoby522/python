file_counts = ["120", "95", "135"]         # From API, CSV, IoT respectively 
avg_time_per_file = 2.45                   # In seconds 
systems_operational = "True"               # String value from a JSON response 
data_sources = {"API": "json", "CSV": "csv", "IoT": "xml"} 
file_sizes = [12.4, 8.9, 15.6, 9.8,10.2]   # In MB
# Convert all file counts into integers
converted_file_counts = [int(k) for k  in file_counts]
print(converted_file_counts)
converted_systems_operational = bool(systems_operational)
print(converted_systems_operational)
print(f"converted_file_counts: {file_counts}, Type:{type(converted_file_counts)}")
total_number = sum(converted_file_counts)
print(total_number)
total_time = total_number * avg_time_per_file
print(round(total_time,1))
avg_file_size = sum(file_sizes) / len(file_sizes)
print(round(avg_file_size,2))
if "API" in data_sources:
    print("key exist")
else:
    print("does not exist")
data_sources["cloud"] = "parquet"
print(data_sources)


