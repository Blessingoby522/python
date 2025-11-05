#Initialize primitive data types with descriptive names
product_count = 150             #Integer for counting items
total_price = 599.7             #Float for monetary calculations
data_source = "API"             #String for text data
is_active = True                #Boolen for status flags
#Demonstrate operations and type checking
print(f"Product count: {product_count}, Type: {type(product_count)}")
print(f"Total cost: {total_price},  Type: {type(total_price)}")
print(f"Data Source: {data_source}, Type: {type(data_source)}")
print(f"Active status: {is_active}, Type: {type(is_active)}")
#String operations common in data engineering
file_path = "/data/pipeline/"
file_name = "user_records.csv"
full_path = file_path + file_name      #String concatenation
print(f"Full file path: {full_path}")