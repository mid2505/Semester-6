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
U_RECENCY, U_FREQUENCY, U_MONETARY, U_TIME = 2.0, 50.0, 12500.0, 98.0
K_VAL = 5
METRIC = 'euclidean'

all_rows, mins, maxs = load_data('transfusion_data.csv')

if all_rows:
    # Normalize Input
    u_norm = [(val - mins[i]) / (maxs[i] - mins[i]) for i, val in enumerate([U_RECENCY, U_FREQUENCY, U_MONETARY, U_TIME])]

    # A. CHOOSE 150 RANDOM RECORDS
    sample_150 = random.sample(all_rows, 150)
    
    print(f"--- Printing 150 Randomly Selected Records ---")
    print(f"{'No.':<5} | {'Raw Data (Rec, Freq, Mon, Time)':<40} | {'Class'}")
    print("-" * 65)
    for idx, row in enumerate(sample_150):
        # Format raw values to 2 decimal places
        formatted_raw = [f"{val:.2f}" for val in row[:4]]
        print(f"{idx+1:<5} | {str(formatted_raw):<40} | {int(row[4])}")

    # B. CALCULATE NORMALIZED DISTANCES & RANK
    ranked_list = []
    for row in sample_150:
        row_norm = [(row[i] - mins[i]) / (maxs[i] - mins[i]) for i in range(4)]
        dist = get_distance(u_norm, row_norm, METRIC)
        ranked_list.append({'dist': dist, 'raw': row[:4], 'label': int(row[4])})

    # C. SORT BY DISTANCE
    ranked_list.sort(key=lambda x: x['dist'])

    # D. PRINT THE K-NEAREST NEIGHBORS
    print(f"\n--- Top {K_VAL} Nearest Neighbors from the Sample ---")
    print(f"{'Rank':<5} | {'Dist':<10} | {'Raw Data (R, F, M, T)':<40} | {'Class'}")
    print("-" * 75)
    
    k_neighbors = ranked_list[:K_VAL]
    for i, item in enumerate(k_neighbors):
        formatted_k_raw = [f"{val:.2f}" for val in item['raw']]
        print(f"{i+1:<5} | {item['dist']:<10.4f} | {str(formatted_k_raw):<40} | {item['label']}")

    # E. PREDICTION LOGIC
    labels = [n['label'] for n in k_neighbors]
    
    # Unweighted
    pred_unweighted = max(set(labels), key=labels.count)
    
    # Weighted
    weights = {}
    for n in k_neighbors:
        w = 1 / (n['dist'] + 1e-5)
        weights[n['label']] = weights.get(n['label'], 0) + w
    pred_weighted = max(weights, key=weights.get)

    print("-" * 75)
    print(f"FINAL PREDICTED CLASS (UNWEIGHTED): {pred_unweighted}")
    print(f"FINAL PREDICTED CLASS (WEIGHTED):   {pred_weighted}")

