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

# --- 3. EXECUTION (NO CMD INPUTS) ---
# SET YOUR VALUES HERE
U_RECENCY, U_FREQUENCY, U_MONETARY, U_TIME = 2.0, 50.0, 12500.0, 98.0
K_VAL = 5
METRIC = 'euclidean'

all_rows, mins, maxs = load_data('transfusion_data.csv')

if all_rows:
    # Normalize Input
    u_norm = [(val - mins[i]) / (maxs[i] - mins[i]) for i, val in enumerate([U_RECENCY, U_FREQUENCY, U_MONETARY, U_TIME])]

    # A. CHOOSE 150 RANDOM RECORDS
    sample_150 = random.sample(all_rows, 150)
    
    # B. CALCULATE NORMALIZED DISTANCES
    ranked_list = []
    for row in sample_150:
        row_norm = [(row[i] - mins[i]) / (maxs[i] - mins[i]) for i in range(4)]
        dist = get_distance(u_norm, row_norm, METRIC)
        ranked_list.append({'dist': dist, 'raw': row[:4], 'label': int(row[4])})

    # C. SORT BY DISTANCE
    ranked_list.sort(key=lambda x: x['dist'])

    # D. PRINT THE K-NEAREST NEIGHBOR RECORDS
    print(f"--- Top {K_VAL} Nearest Neighbors (from 150 random samples) ---")
    print(f"{'Rank':<5} | {'Distance':<10} | {'Raw Data (R, F, M, T)':<35} | {'Class'}")
    print("-" * 70)
    
    k_neighbors = ranked_list[:K_VAL]
    for i, item in enumerate(k_neighbors):
        print(f"{i+1:<5} | {item['dist']:<10.4f} | {str(item['raw']):<35} | {item['label']}")

    # E. PREDICTION
    labels = [n['label'] for n in k_neighbors]
    
    # Unweighted
    pred_unweighted = max(set(labels), key=labels.count)
    
    # Weighted
    weights = {}
    for n in k_neighbors:
        w = 1 / (n['dist'] + 1e-5)
        weights[n['label']] = weights.get(n['label'], 0) + w
    pred_weighted = max(weights, key=weights.get)

    print("-" * 70)
    print(f"PREDICTED CLASS (UNWEIGHTED): {pred_unweighted}")
    print(f"PREDICTED CLASS (WEIGHTED):   {pred_weighted}")

