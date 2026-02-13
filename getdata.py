import pandas as pd

from analysis import changeData


def getData(csv_path, column='bust', output_path='b.csv'):
    df = pd.read_csv(csv_path)
    bust_data = df[column]
    new_vals = []
    for i in range(len(bust_data)):
        curr = float(bust_data.iloc[i])
        new_vals.append(changeData(curr))

    out_df = pd.DataFrame({'Data': new_vals})
    out_df.to_csv(output_path, index=False)
    return new_vals