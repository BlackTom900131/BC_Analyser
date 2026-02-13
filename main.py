import pandas as pd

from analysis import analyzeDataWithTarget, longest_fall
from getdata import getDataFromCSV

def main():
    
    # Load new_vals from CSV (bust6 column)
    new_vals = getDataFromCSV('CSVs//a.csv')
    print(f'Loaded {len(new_vals)} values from Data file.')
    
    # Analyze longest fall with target
    target = 1.3
    longest_fall_length = longest_fall(new_vals, target)

    print(f'\n========================= \ntarget is {target} \n-------- \nLongest fall length: {longest_fall_length} \n=========================\n')

    analyzeDataWithTarget(new_vals, 2, 16, 80)
if __name__ == '__main__':
    main()