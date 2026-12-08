# Necessary Packages
import pandas as pd
import numpy as np
import seaborn as sb
import matplotlib.pyplot as plt


# Reading in Data
df = pd.read_csv("AI_Usage_and_Impact_on_Students_and_Professionals.csv")


# Swapping gender titles so that they fall into larger groupings
swap_1 = {
    "M": "m",
    "male": "m",
    "MALE": "m",
    "Male": "m",
    "F": "f",
    "female": "f",
    "Female": "f",
    "FEMALE": "f"
}
df["Gender"] = df["Gender"].replace(mapping)


# Adding Function to list off unique values. 
def unique_values(df, column):
    values = df[column].unique()
    print(f"{column}: {len(values)} unique values")
    for v in values:
        print(v)
    return values


# Adding save functionality
df.to_csv(file_path, index=False)
