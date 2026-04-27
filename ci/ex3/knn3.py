import csv
import math
import random

# --- 1. DISTANCE FUNCTION ---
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
            next(reader)  # Skip header
            for row in reader:
                if not row or len(row) < 5: continue
                dataset.append([float(x) for x in row])
    except FileNotFoundError:
        return None, None, None

    X_only = [r[:4] for r in dataset]
    mins = [min(col) for col in zip(*X_only)]
    maxs = [max(col) for col in zip(*X_only)]
    return dataset, mins, maxs

# --- 3. EXECUTION ---
all_rows, mins, maxs = load_data('transfusion_data.csv')

if all_rows:
    # A. User Inputs
    print("--- Enter Unknown Data to Predict ---")
    u_r = float(input("Recency: "))
    u_f = float(input("Frequency: "))
    u_m = float(input("Monetary: "))
    u_t = float(input("Time: "))
    u_raw = [u_r, u_f, u_m, u_t]
    
    k_val = int(input("Enter K value: "))
    metric_choice = input("Metric (euclidean/manhattan): ").lower()

    # Normalize user input using the full dataset bounds
    u_norm = [(u_raw[i] - mins[i]) / (maxs[i] - mins[i]) for i in range(4)]

    # B. CHOOSE 15 RANDOM DATA POINTS
    random_15_sample = random.sample(all_rows, 15)
    
    # C. CALCULATE DISTANCE & RANK
    ranked_list = []
    for row in random_15_sample:
        # Normalize the sampled row
        row_norm = [(row[i] - mins[i]) / (maxs[i] - mins[i]) for i in range(4)]
        dist = get_distance(u_norm, row_norm, metric_choice)
        ranked_list.append({'dist': dist, 'raw': row[:4], 'label': int(row[4])})

    # D. SORT THE 15 RECORDS BY DISTANCE
    ranked_list.sort(key=lambda x: x['dist'])

    print("\n" + "="*80)
    print(f"{'RANK':<5} | {'DISTANCE':<10} | {'RAW DATA (R, F, M, T)':<35} | {'CLASS'}")
    print("-" * 80)
    for i, item in enumerate(ranked_list):
        # We only mark the ones that fall within the K-value
        status = "<-- K-NEIGHBOR" if i < k_val else ""
        print(f"{i+1:<5} | {item['dist']:<10.4f} | {str(item['raw']):<35} | {item['label']} {status}")
    print("="*80)

    # E. EXTRACT TOP K NEIGHBORS AND PREDICT
    k_neighbors = ranked_list[:k_val]
    neighbor_labels = [n['label'] for n in k_neighbors]

    # Weighted and Unweighted Prediction
    pred_unweighted = max(set(neighbor_labels), key=neighbor_labels.count)
    
    weights = {}
    for n in k_neighbors:
        w = 1 / (n['dist'] + 1e-5)
        weights[n['label']] = weights.get(n['label'], 0) + w
    pred_weighted = max(weights, key=weights.get)

    print(f"\nValues used for prediction (Top {k_val}):")
    for i in range(k_val):
        print(f"Neighbor {i+1}: {k_neighbors[i]['raw']} (Class {k_neighbors[i]['label']})")

    print(f"\nFINAL PREDICTION (Unweighted): Class {pred_unweighted}")
    print(f"FINAL PREDICTION (Weighted):   Class {pred_weighted}")

# Would you like me to add a seed to the randomizer so you get the same 15 records every time for testing?

