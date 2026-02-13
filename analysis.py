import pandas as pd


def changeItemTo(item, threshold=2):
    if item >= threshold:
        return threshold
    else:
        return 0


def changeData(data, output_path='Result\convertResult.csv'):
    changed_vals = []
    total = 0.00
    for i in range(len(data)):
        total += data[i]
        changed_vals.append(changeItemTo(data[i], 2))
    out_df = pd.DataFrame({'Data': changed_vals})
    out_df.to_csv(output_path, index=False)
    return changed_vals


def longest_combo(values, target):
    longest = 0
    current = 0
    for v in values:
        if v >= target:
            current += 1
            if current > longest:
                longest = current
        else:
            current = 0
    return longest


def longest_fall(values, target):
    longest = 0
    current = 0
    for v in values:
        if v < target:
            current += 1
            if current > longest:
                longest = current
        else:
            current = 0
    return longest

def analyzeData(values, window_size=100):
    for i in range(len(values) - window_size):
        window = values[i:i+window_size]
        longest_fall_length = longest_fall(window, 2)
        print(f'Longest fall length: {longest_fall_length}')