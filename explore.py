import pandas as pd
import glob

for f in glob.glob("*.csv"):
    df = pd.read_csv(f)
    print("FILE:", f, df.shape)
    print(list(df.columns))
    print(df.head(2))