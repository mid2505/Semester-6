import csv
import math
import random

# --- 1. MATH FUNCTIONS ---
def get_distance(p1, p2, metric='euclidean'):
    if metric == 'manhattan':
        return sum(abs(a - b) for a, b in zip(p1, p2))
    return math.sqrt(sum((a - b)**2 for a, b in zip(p1, p2)))

# --- 2. DATA LOADING & NORMALIZATION ---
def load_data(filename):
    dataset = []
    try:
        with open(filename, 'r') as file:
            reader = csv.reader(file, delimiter='\t')
            next(reader)
            for row in reader:
                if not row or len(row) < 5: continue
                dataset.append([float(x) for x in row])
    except FileNotFoundError:
        return None, None, None

    X_only = [r[:4] for r in dataset]
    mins = [min(col) for col in zip(*X_only)]
    maxs = [max(col) for col in zip(*X_only)]
    return dataset, mins, maxs

# --- 3. MAIN EXECUTION ---
all_rows, mins, maxs = load_data('transfusion_data.csv')

if all_rows:
    # A. Get User Inputs
    print("--- Enter Unknown Data ---")
    u_r = float(input("Recency: "))
    u_f = float(input("Frequency: "))
    u_m = float(input("Monetary: "))
    u_t = float(input("Time: "))
    u_raw = [u_r, u_f, u_m, u_t]
    
    k_val = int(input("\nEnter K value: "))
    metric_choice = input("Enter Metric (euclidean / manhattan): ").strip().lower()

    # Normalize User Input
    u_norm = [(u_raw[i] - mins[i]) / (maxs[i] - mins[i]) for i in range(4)]

    # B. Choose 150 Random Data Points
    sample_150 = random.sample(all_rows, 150)
    
    print(f"\n--- Printing 150 Randomly Selected Records ---")
    print(f"{'No.':<5} | {'Raw Data (R, F, M, T)':<40} | {'Class'}")
    print("-" * 65)
    for idx, row in enumerate(sample_150):
        fmt_row = [f"{val:.2f}" for val in row[:4]]
        print(f"{idx+1:<5} | {str(fmt_row):<40} | {int(row)}")

    # C. Calculate Distances & Sort
    ranked_list = []
    for row in sample_150:
        row_norm = [(row[i] - mins[i]) / (maxs[i] - mins[i]) for i in range(4)]
        dist = get_distance(u_norm, row_norm, metric_choice)
        ranked_list.append({'dist': dist, 'raw': row[:4], 'label': int(row)})

    ranked_list.sort(key=lambda x: x['dist'])

    # D. Top K Nearest Neighbors
    print(f"\n--- Top {k_val} Nearest Neighbors ---")
    print(f"{'Rank':<5} | {'Dist':<10} | {'Raw Data (R, F, M, T)':<40} | {'Class'}")
    print("-" * 75)
    
    k_neighbors = ranked_list[:k_val]
    labels_in_k = []
    for i, item in enumerate(k_neighbors):
        labels_in_k.append(item['label'])
        fmt_k_raw = [f"{val:.2f}" for val in item['raw']]
        print(f"{i+1:<5} | {item['dist']:<10.4f} | {str(fmt_k_raw):<40} | {item['label']}")

    # E. VOTING MECHANISM & CALCULATION
    # Count occurrences of each class
    count_0 = labels_in_k.count(0)
    count_1 = labels_in_k.count(1)

    print("\n" + "="*40)
    print("VOTING CALCULATION")
    print(f"Total Class 0 Neighbors: {count_0}")
    print(f"Total Class 1 Neighbors: {count_1}")
    print("-" * 40)

    # Final Prediction
    pred_unweighted = max(set(labels_in_k), key=labels_in_k.count)
    
    # Weighted Voting logic
    weights = {0: 0.0, 1: 0.0}
    for n in k_neighbors:
        w = 1 / (n['dist'] + 1e-5)
        weights[n['label']] += w

    print(f"Weighted Score Class 0: {weights[0]:.4f}")
    print(f"Weighted Score Class 1: {weights[1]:.4f}")
    print("-" * 40)
    
    pred_weighted = 0 if weights[0] > weights[1] else 1

    print(f"PREDICTED CLASS (UNWEIGHTED): {pred_unweighted}")
    print(f"PREDICTED CLASS (WEIGHTED):   {pred_weighted}")
    print("="*40)

