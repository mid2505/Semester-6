import pandas as pd
import numpy as np
from collections import Counter

# --- STEP 1: LOAD LOCAL DATA ---
try:
    # Ensure the filename matches EXACTLY what you saved on your computer
    df = pd.read_csv('transfusion_data.csv')
    print("Dataset loaded successfully!")
    print(df.head()) # Shows the first 5 rows to verify columns
except FileNotFoundError:
    print("Error: 'transfusion_data.csv' not found. Make sure the CSV is in the same folder as this script.")
    exit()

# Set columns (Recency, Frequency, Monetary, Time, Donated)
# We use .iloc to pick columns by index in case your CSV has different headers
X = df.iloc[:, 0:4].values  # First 4 columns are features
y = df.iloc[:, 4].values    # 5th column is the target (Donated)

# --- STEP 2: FUNCTIONS ---
def get_distance(p1, p2, metric='euclidean'):
    if metric == 'manhattan':
        return np.sum(np.abs(p1 - p2))
    return np.sqrt(np.sum((p1 - p2)**2))

def knn_predict(X_train, y_train, x_test, k=3, metric='euclidean', weighted=False):
    distances = []
    for i in range(len(X_train)):
        dist = get_distance(x_test, X_train[i], metric)
        distances.append((dist, y_train[i]))
    
    distances.sort(key=lambda x: x[0])
    neighbors = distances[:k]
    
    if not weighted:
        votes = [n[1] for n in neighbors]
        return Counter(votes).most_common(1)[0][0]
    else:
        weights = {}
        for dist, label in neighbors:
            w = 1 / (dist + 1e-5)
            weights[label] = weights.get(label, 0) + w
        return max(weights, key=weights.get)

# --- STEP 3: USER INPUT & SCALING ---
print("\n--- Blood Transfusion Prediction ---")
try:
    r = float(input("Enter Recency (months): "))
    f = float(input("Enter Frequency (times): "))
    m = float(input("Enter Monetary (c.c. blood): "))
    t = float(input("Enter Time (months): "))
    
    user_raw = np.array([r, f, m, t])

    k_val = int(input("Enter K (e.g., 5): "))
    metric_choice = input("Metric (euclidean/manhattan): ").strip().lower()
    is_weighted = input("Weighted voting? (yes/no): ").strip().lower() == 'yes'

    # Min-Max Normalization based on the local file data
    X_min = X.min(axis=0)
    X_max = X.max(axis=0)
    
    X_train_norm = (X - X_min) / (X_max - X_min)
    user_norm = (user_raw - X_min) / (X_max - X_min)

    # Run Algorithm
    result = knn_predict(X_train_norm, y, user_norm, k=k_val, metric=metric_choice, weighted=is_weighted)
    
    status = "Likely to Donate" if result == 1 else "Unlikely to Donate"
    print(f"\nPrediction for your input: {status} (Class {result})")

except ValueError:
    print("Please enter valid numbers.")

