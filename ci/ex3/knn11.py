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

# --- 3. CONFIGURATION (NO CMD INPUTS) ---
# Set your unknown data and parameters here
U_R, U_F, U_M, U_T = 2.0, 50.0, 12500.0, 98.0
K_VAL = 5
METRIC_CHOICE = 'euclidean' 

all_rows, mins, maxs = load_data('transfusion_data.csv')

if all_rows:
    # Normalize the hardcoded input
    u_raw = [U_R, U_F, U_M, U_T]
    u_norm = [(u_raw[i] - mins[i]) / (maxs[i] - mins[i]) for i in range(4)]

    # A. CHOOSE 150 RANDOM RECORDS
    sample_150 = random.sample(all_rows, 150)
    
    print(f"--- Printing 150 Randomly Selected Records ---")
    print(f"{'No.':<5} | {'Raw Data (R, F, M, T)':<40} | {'Class'}")
    print("-" * 65)
    for idx, row in enumerate(sample_150):
        fmt_row = [f"{val:.2f}" for val in row[:4]]
        # FIX: Access the label using row[4] instead of int(row)
        label = int(row[4])
        print(f"{idx+1:<5} | {str(fmt_row):<40} | {label}")

    # B. CALCULATE DISTANCES & RANK
    ranked_list = []
    for row in sample_150:
        row_norm = [(row[i] - mins[i]) / (maxs[i] - mins[i]) for i in range(4)]
        dist = get_distance(u_norm, row_norm, METRIC_CHOICE)
        ranked_list.append({'dist': dist, 'raw': row[:4], 'label': int(row[4])})

    ranked_list.sort(key=lambda x: x['dist'])

    # C. TOP K NEAREST NEIGHBORS
    print(f"\n--- Top {K_VAL} Nearest Neighbors ---")
    print(f"{'Rank':<5} | {'Dist':<10} | {'Raw Data (R, F, M, T)':<40} | {'Class'}")
    print("-" * 75)
    
    k_neighbors = ranked_list[:K_VAL]
    labels_in_k = [n['label'] for n in k_neighbors]
    
    for i, item in enumerate(k_neighbors):
        fmt_k_raw = [f"{val:.2f}" for val in item['raw']]
        print(f"{i+1:<5} | {item['dist']:<10.4f} | {str(fmt_k_raw):<40} | {item['label']}")

    # D. VOTING CALCULATION
    count_0 = labels_in_k.count(0)
    count_1 = labels_in_k.count(1)

    print("\n" + "="*45)
    print(f"VOTING CALCULATION FOR K={K_VAL}")
    print(f"Total Class 0 Neighbors: {count_0}")
    print(f"Total Class 1 Neighbors: {count_1}")
    print("-" * 45)

    # Weighted Calculation
    w_scores = {0: 0.0, 1: 0.0}
    for n in k_neighbors:
        dist_w = 1 / (n['dist'] + 1e-5)
        w_scores[n['label']] += dist_w

    print(f"Weighted Score Class 0: {w_scores[0]:.4f}")
    print(f"Weighted Score Class 1: {w_scores[1]:.4f}")
    print("-" * 45)
    
    pred_unweighted = max(set(labels_in_k), key=labels_in_k.count)
    pred_weighted = 0 if w_scores[0] > w_scores[1] else 1

    print(f"FINAL PREDICTION (UNWEIGHTED): Class {pred_unweighted}")
    print(f"FINAL PREDICTION (WEIGHTED):   Class {pred_weighted}")
    print("="*45)


