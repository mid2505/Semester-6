import csv
import math
import random

# --- 1. DISTANCE FUNCTION ---
def get_distance(p1, p2, metric='euclidean'):
    if metric == 'manhattan':
        return sum(abs(a - b) for a, b in zip(p1, p2))
    return math.sqrt(sum((a - b)**2 for a, b in zip(p1, p2)))

# --- 2. DATA LOADING & MIN-MAX LOGIC ---
def load_data(filename):
    raw_rows = []
    try:
        with open(filename, 'r') as file:
            reader = csv.reader(file, delimiter='\t')
            next(reader)  # Skip header
            for row in reader:
                if not row or len(row) < 5: continue
                raw_rows.append([float(x) for x in row])
    except FileNotFoundError:
        print("File not found!")
        return None, None, None
    
    # Calculate global min/max for normalization
    X_only = [r[:4] for r in raw_rows]
    mins = [min(col) for col in zip(*X_only)]
    maxs = [max(col) for col in zip(*X_only)]
    
    return raw_rows, mins, maxs

# --- 3. MAIN EXECUTION ---
dataset, mins, maxs = load_data('transfusion_data.csv')

if dataset:
    # A. Get User Inputs
    print("--- Enter Unknown Data ---")
    u_r = float(input("Recency: "))
    u_f = float(input("Frequency: "))
    u_m = float(input("Monetary: "))
    u_t = float(input("Time: "))
    u_raw = [u_r, u_f, u_m, u_t]
    
    # Normalize user input immediately
    u_norm = [(u_raw[i] - mins[i]) / (maxs[i] - mins[i]) for i in range(4)]

    k_val = int(input("K value: "))
    metric_choice = input("Metric (euclidean/manhattan): ").lower()

    # B. Pick 15 Random Rows
    random_15 = random.sample(dataset, 15)
    
    print("\n--- 15 Random Sets Chosen ---")
    for row in random_15:
        print(f"Raw: {row[:4]} | Class: {row[4]}")

    # C. Calculate Normalized Distance and Rank
    ranked_list = []
    for row in random_15:
        # Normalize this specific row for distance calculation
        row_norm = [(row[i] - mins[i]) / (maxs[i] - mins[i]) for i in range(4)]
        
        dist = get_distance(u_norm, row_norm, metric_choice)
        ranked_list.append({
            'dist': dist,
            'raw': row[:4],
            'label': row[4]
        })

    # D. Sort by Distance
    ranked_list.sort(key=lambda x: x['dist'])

    print("\n--- Sorted 15 Records with Rank (Based on Norm Distance) ---")
    print(f"{'Rank':<5} | {'Dist':<10} | {'Raw Features':<35} | {'Class'}")
    print("-" * 65)
    for i, item in enumerate(ranked_list):
        print(f"{i+1:<5} | {item['dist']:<10.4f} | {str(item['raw']):<35} | {item['label']}")

    # E. Select top K and Predict
    k_neighbors = ranked_list[:k_val]
    labels = [n['label'] for n in k_neighbors]
    
    # Unweighted Prediction
    pred_unweighted = max(set(labels), key=labels.count)
    
    # Weighted Prediction
    weights = {}
    for n in k_neighbors:
        w = 1 / (n['dist'] + 1e-5)
        weights[n['label']] = weights.get(n['label'], 0) + w
    pred_weighted = max(weights, key=weights.get)

    print("\n" + "="*40)
    print(f"FINAL RESULT FOR K={k_val}")
    print(f"Unweighted Class: {pred_unweighted}")
    print(f"Weighted Class:   {pred_weighted}")
    print("="*40)

