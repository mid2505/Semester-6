import csv
import math

# --- 1. DISTANCE FUNCTIONS ---
def get_distance(p1, p2, metric='euclidean'):
    if metric == 'manhattan':
        return sum(abs(a - b) for a, b in zip(p1, p2))
    return math.sqrt(sum((a - b)**2 for a, b in zip(p1, p2)))

# --- 2. DATA LOADING & MIN-MAX NORMALIZATION ---
def load_and_normalize(filename):
    raw_data = []
    try:
        with open(filename, 'r') as file:
            reader = csv.reader(file, delimiter='\t')
            next(reader)  # Skip header
            for row in reader:
                # Handle empty lines or incomplete rows
                if not row or len(row) < 5:
                    continue
                raw_data.append([float(x) for x in row])
    except FileNotFoundError:
        print(f"Error: {filename} not found.")
        return None, None, None, None

    X = [row[:4] for row in raw_data]
    y = [row[4] for row in raw_data]

    # Find Min and Max for scaling
    mins = [min(col) for col in zip(*X)]
    maxs = [max(col) for col in zip(*X)]

    # Apply Min-Max Normalization
    X_norm = [[(row[i] - mins[i]) / (maxs[i] - mins[i]) for i in range(4)] for row in X]

    return X_norm, y, mins, maxs

# --- 3. KNN PREDICT FUNCTION ---
def knn_predict(X_train, y_train, x_test, k, metric, weighted):
    distances = []
    for i in range(len(X_train)):
        d = get_distance(x_test, X_train[i], metric)
        distances.append((d, y_train[i]))

    # Sort by distance (index 0)
    distances.sort(key=lambda x: x[0])
    neighbors = distances[:k]

    if not weighted:
        # Simple Majority Vote
        votes = [n[1] for n in neighbors]
        return max(set(votes), key=votes.count)
    else:
        # Weighted Voting (1/dist)
        weights = {}
        for d, label in neighbors:
            w = 1 / (d + 1e-5)
            weights[label] = weights.get(label, 0) + w
        return max(weights, key=weights.get)

# --- 4. MAIN EXECUTION ---
X_norm, y, mins, maxs = load_and_normalize('transfusion_data.csv')

if X_norm:
    print("--- Enter Unknown Data Details ---")
    u_r = float(input("Enter Recency (months): "))
    u_f = float(input("Enter Frequency (times): "))
    u_m = float(input("Enter Monetary (c.c.): "))
    u_t = float(input("Enter Time (months): "))
    
    k_val = int(input("\nEnter K value (e.g., 3 or 5): "))
    metric_choice = input("Enter Metric (euclidean / manhattan): ").strip().lower()

    # Normalize User Input using training data bounds
    user_raw = [u_r, u_f, u_m, u_t]
    user_norm = [(user_raw[i] - mins[i]) / (maxs[i] - mins[i]) for i in range(4)]

    # Get Predictions for both mechanisms
    res_unweighted = knn_predict(X_norm, y, user_norm, k_val, metric_choice, weighted=False)
    res_weighted = knn_predict(X_norm, y, user_norm, k_val, metric_choice, weighted=True)

    # --- OUTPUT RESULTS ---
    print("\n" + "="*30)
    print(f"PREDICTION RESULTS FOR: {user_raw}")
    print(f"Metric: {metric_choice.capitalize()} | K: {k_val}")
    print("-" * 30)
    print(f"Unweighted Voting: Class {res_unweighted} ({'Likely' if res_unweighted == 1.0 else 'Unlikely'})")
    print(f"Weighted Voting:   Class {res_weighted} ({'Likely' if res_weighted == 1.0 else 'Unlikely'})")
    print("="*30)

