import csv
import math
import random

# --- 1. DISTANCE & MATH FUNCTIONS ---
def get_distance(p1, p2, metric='euclidean'):
    if metric == 'manhattan':
        return sum(abs(a - b) for a, b in zip(p1, p2))
    return math.sqrt(sum((a - b)**2 for a, b in zip(p1, p2)))

# --- 2. DATA LOADING & NORMALIZATION ---
def load_and_normalize(filename):
    raw_data = []
    try:
        with open(filename, 'r') as file:
            reader = csv.reader(file, delimiter='\t')
            next(reader)  # Skip header
            for row in reader:
                if not row or len(row) < 5: continue
                raw_data.append([float(x) for x in row])
    except FileNotFoundError:
        return None, None, None, None

    X = [row[:4] for row in raw_data]
    y = [row[4] for row in raw_data]
    
    mins = [min(col) for col in zip(*X)]
    maxs = [max(col) for col in zip(*X)]
    X_norm = [[(row[i] - mins[i]) / (maxs[i] - mins[i]) for i in range(4)] for row in X]
    
    # Combine X_norm and y into a single record list
    records = []
    for i in range(len(X_norm)):
        records.append({'features': X_norm[i], 'label': y[i]})
    return records, mins, maxs

# --- 3. MAIN EXECUTION ---
all_records, mins, maxs = load_and_normalize('transfusion_data.csv')

if all_records:
    # A. Get User Inputs
    print("--- User Input for Unknown Value ---")
    u_r = float(input("Recency: "))
    u_f = float(input("Frequency: "))
    u_m = float(input("Monetary: "))
    u_t = float(input("Time: "))
    user_norm = [(u_r - mins[i]) / (maxs[i] - mins[i]) for i in range(4)]

    k_val = int(input("K Value: "))
    metric_choice = input("Metric (euclidean/manhattan): ").lower()
    is_weighted = input("Weighted? (yes/no): ").lower() == 'yes'

    # B. Choose 15 Random Records
    random_15 = random.sample(all_records, 15)
    print("\n--- 15 Randomly Chosen Records (Unsorted) ---")
    for r in random_15:
        print(f"Features: {[round(v, 3) for v in r['features']]} | Label: {r['label']}")

    # C. Calculate Distances for these 15 and Sort by Rank
    ranked_list = []
    for r in random_15:
        dist = get_distance(user_norm, r['features'], metric_choice)
        ranked_list.append({'dist': dist, 'features': r['features'], 'label': r['label']})
    
    # Sort by distance
    ranked_list.sort(key=lambda x: x['dist'])

    print("\n--- Sorted 15 Records with Rank ---")
    print(f"{'Rank':<5} | {'Distance':<10} | {'Label'}")
    for i, r in enumerate(ranked_list):
        print(f"{i+1:<5} | {r['dist']:<10.4f} | {r['label']}")

    # D. Take top K from sorted list and predict
    k_neighbors = ranked_list[:k_val]
    print(f"\n--- Top {k_val} Neighbors Selected ---")
    
    labels = [n['label'] for n in k_neighbors]
    if not is_weighted:
        prediction = max(set(labels), key=labels.count)
    else:
        weights = {}
        for n in k_neighbors:
            w = 1 / (n['dist'] + 1e-5)
            weights[n['label']] = weights.get(n['label'], 0) + w
        prediction = max(weights, key=weights.get)

    print(f"\nFINAL PREDICTION: {'Likely' if prediction == 1.0 else 'Unlikely'} (Class {prediction})")

