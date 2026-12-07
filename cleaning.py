import pandas as pd
df = pd.read_csv("AI_Usage_and_Impact_on_Students_and_Professionals.csv")

swap_1 = {
    "M": "male",
    "m": "male",
    "F": "female",
    "f": "female"
}
df["Gender"] = df["Gender"].replace(mapping)
