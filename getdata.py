import pandas as pd
from pathlib import Path


def getDataFromCSV(csv_path, column='bust', output_path='Result//data.csv', is_output=True):
    df = pd.read_csv(csv_path)
    bust_data = df[column]
    bust_list = bust_data.tolist()
    if is_output:
        out_df = pd.DataFrame({'Data': bust_list})
        out_df.to_csv(output_path, index=False, header=False)
    return bust_list
