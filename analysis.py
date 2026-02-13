import pandas as pd


def changeItemTo(item, threshold=2):
    if item >= threshold:
        return threshold
    else:
        return 0


def changeData(data, output_path=r'Result\convertResult.csv'):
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


def is_over_percent(values, threshold=2, percent=80):
    if len(values) < 2:
        return False

    count = sum(1 for v in values if v > threshold)
    return (count * 100 / len(values)) >= percent

def calculate_percentage_over_threshold(values, threshold=2):
    if len(values) == 0:
        return 0.0
    count = sum(1 for v in values if v >= threshold)
    return (count * 100 / len(values))

def analyzeDataWithTarget(values, target, window_size=20, success_percentage=80, range_maxsize=100, range_midsize=40, range_minsize=20):
    counter = 0
    i = 99
    results = []
    while i <= len(values) - window_size:
        temp = values[i:i+window_size]
        if is_over_percent(temp, target, success_percentage):
            counter += 1
            temp100 = values[i-100:i]
            temp40 = values[i-40:i]
            temp20 = values[i-20:i]
            tempdouble = values[i-window_size*2:i]
            percentage100 = calculate_percentage_over_threshold(temp100, target)
            percentage40 = calculate_percentage_over_threshold(temp40, target)
            percentage20 = calculate_percentage_over_threshold(temp20, target)
            percentageDouble = calculate_percentage_over_threshold(tempdouble, target)
            
            result_entry = {
                'counter': counter,
                'range_index': (i-100, i-1),
                'percentage100': percentage100,
                'percentage40': percentage40,
                'percentage20': percentage20,
                'percentageDouble': percentageDouble,
                'temp': temp,
                'temp100': temp100,
            }
            results.append(result_entry)
            
            # Also print for console output
            print("==========================================================")
            print("percentage over threshold in last 100: {:.2f}%".format(percentage100))
            print("percentage over threshold in last 40: {:.2f}%".format(percentage40))
            print("percentage over threshold in last 20: {:.2f}%".format(percentage20))
            print("percentage over threshold in last double window: {:.2f}%".format(percentageDouble))
            print("range of last 100: {first_index} to {last_index}".format(first_index=i-100, last_index=i-1))
            print("\nCurrent window ({} values):".format(window_size))
            colored_temp = []
            for val in temp:
                if val < target:
                    colored_temp.append(f"\033[41m\033[33m {val} \033[0m")
                else:
                    colored_temp.append(f"\033[44m\033[33m {val} \033[0m")
            print(" ".join(colored_temp))
            print("\nValues in last 100:")
            colored_values = []
            for val in temp100:
                if val < target:
                    colored_values.append(f"\033[41m\033[33m {val} \033[0m")
                else:
                    colored_values.append(f"\033[44m\033[33m {val} \033[0m")
            print(" ".join(colored_values))
            print("==========================================================")
            i += window_size
        else:
            i += 1
    
    return results

