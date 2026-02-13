import pandas as pd

from analysis import changeData1, longest_fall
from getdata import getData
from graphs import show_graphs


def main():
    # Read the CSV file
    df = pd.read_csv('0a.csv')

    # Extract the bust and index columns (used for graphing)
    bust_data = df['bust']
    indices = df['index']

    # Load new_vals from CSV (bust6 column)
    new_vals = getData('0a.csv')
    new_vals.reverse()

    # Build changed_vals and keep same ordering as original
    changed_vals = changeData1(new_vals)
    changed_vals.reverse()

    # show_graphs(indices, bust_data, new_vals, changed_vals)
    longest_fall_length = longest_fall(new_vals, 2)
    print(f'Longest fall length: {longest_fall_length}')

if __name__ == '__main__':
    main()