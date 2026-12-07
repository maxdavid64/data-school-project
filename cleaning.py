import pandas as pd
import numpy as np
import seaborn as sb
import matplotlib.pyplot as plt

df = pd.read_csv("AI_Usage_and_Impact_on_Students_and_Professionals.csv")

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

df.to_csv(file_path, index=False)
