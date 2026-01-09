# Path of the CSV file that contains the dataset
file_name = "C:/Users/sriva/myfolders/sems/sem32/ml_lab/data.csv"

# Open the CSV file in read mode and read all lines
with open(file_name, "r") as file:
    lines = file.readlines()

# Extract column names from the first line of the file
headers = lines[0].strip().split(",")

# Extract the remaining rows as data
rows = [line.strip().split(",") for line in lines[1:]]

# Display available column names to the user
print("Available columns:")
for h in headers:
    print(h)

# Ask user to choose a column for analysis
column_name = input("\nEnter column name: ")

# Ask user to specify the type of data in that column
data_type = input(
    "Enter data type (nominal/ordinal/discrete/continuous/interval/ratio): "
).lower()

# Find the index of the selected column
col_index = headers.index(column_name)

# Extract all values from the selected column
data = [row[col_index] for row in rows]


# Function to calculate mean (average) of numeric data
def mean(data):
    return sum(data) / len(data)


# Function to calculate median for numeric data
def numeric_median(data):
    data = sorted(data)
    n = len(data)
    if n % 2 == 1:
        return data[n // 2]
    else:
        return (data[n // 2 - 1] + data[n // 2]) / 2


# Function to calculate median for ordinal (rank-based) data
def ordinal_median(data):
    data = sorted(data)
    n = len(data)
    return data[n // 2]


# Function to calculate mode (most frequent value)
def mode(data):
    freq = {}
    for x in data:
        freq[x] = freq.get(x, 0) + 1
    max_freq = max(freq.values())
    return [k for k, v in freq.items() if v == max_freq]


# Function to calculate variance of numeric data
def variance(data):
    m = mean(data)
    return sum((x - m) ** 2 for x in data) / (len(data) - 1)


# Function to calculate standard deviation
def std_deviation(data):
    return variance(data) ** 0.5


# Display results based on the selected data type
print("\nResults:")

# Nominal data: only mode is meaningful
if data_type == "nominal":
    print("Mode:", mode(data))
    print("Mean: Not applicable")
    print("Median: Not applicable")
    print("Variance: Not applicable")
    print("Standard Deviation: Not applicable")

# Ordinal data: mode and median are meaningful
elif data_type == "ordinal":
    ordered_data = sorted(data)
    print("Mode:", mode(ordered_data))
    print("Median:", ordinal_median(ordered_data))
    print("Mean: Not applicable")
    print("Variance: Not applicable")
    print("Standard Deviation: Not applicable")

# Numeric data types: all statistical measures apply
elif data_type in ["discrete", "continuous", "interval", "ratio"]:
    numeric_data = [float(x) for x in data]
    print("Mean:", mean(numeric_data))
    print("Median:", numeric_median(numeric_data))
    print("Mode:", mode(numeric_data))
    print("Variance:", variance(numeric_data))
    print("Standard Deviation:", std_deviation(numeric_data))

# Invalid data type entered by the user
else:
    print("Invalid data type")
