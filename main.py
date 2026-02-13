import pandas as pd

from analysis import changeData, longest_fall
from getdata import getDataFromCSV

def main():
    
    # Load new_vals from CSV (bust6 column)
    new_vals = getDataFromCSV('CSVs//0a.csv')
    print(f'Loaded {len(new_vals)} values from CSV.')
    # Build changed_vals and keep same ordering as original
    changed_vals = changeData(new_vals)
    changed_vals.reverse()

    # show_graphs(indices, bust_data, new_vals, changed_vals)
    longest_fall_length = longest_fall(new_vals, 2)
    print(f'Longest fall length: {longest_fall_length}')

if __name__ == '__main__':
    main()