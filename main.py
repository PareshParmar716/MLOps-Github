import pandas as pd
import os

# Create a sample DataFrame with column names
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "City": ["New York", "Los Angeles", "Chicago"],
}

df = pd.DataFrame(data)

# # Adding new row to df for V2
new_row_loc = {"Name": "GF1", "Age": 20, "City": "City1"}
df.loc[len(df.index)] = new_row_loc

# Adding new row to df for V2
new_row_loc22 = {"Name": "GF2", "Age": 23, "City": "City3"}
df.loc[len(df.index)] = new_row_loc22


# # Adding new row to df for V3
new_row_loc2 = {"Name": "GF2", "Age": 30, "City": "City2"}
df.loc[len(df.index)] = new_row_loc2


# # Adding new row to df for V3
new_row_loc11 = {"Name": "GF11", "Age": 11, "City": "City11"}
df.loc[len(df.index)] = new_row_loc11

# Adding new row to df for V3
new_row_loc111 = {"Name": "GF11", "Age": 11, "City": "City11", "City2": "City11"}
df.loc[len(df.index)] = new_row_loc111

# Adding new row to df for V3
new_row_loc11111 = {"Name": "GF111", "Age": 111, "City": "City111", "City21": "City111"}
df.loc[len(df.index)] = new_row_loc11111

new_row_loc111112 = {
    "Name": "GF1112",
    "Age": 2111,
    "City2": "City1112",
    "City221": "City111",
}
df.loc[len(df.index)] = new_row_loc111112
# Ensure the "data" directory exists at the root level
data_dir = "data"
os.makedirs(data_dir, exist_ok=True)

# Define the file path
file_path = os.path.join(data_dir, "sample_data.csv")

# Save the DataFrame to a CSV file, including column names
df.to_csv(file_path, index=False)

print(f"CSV file saved to {file_path}")
