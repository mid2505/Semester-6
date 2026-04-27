mport pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

# -------- USER INPUT --------
dataset_name = input("Enter dataset CSV file name (with .csv): ")
n_trees = int(input("Enter number of decision trees: "))
splits_input = input("Enter splits (e.g., 60-40,75-25,80-20): ")

# Convert splits into test_size
splits = []
split_labels = []
for s in splits_input.split(','):
    s = s.strip()
    try:
        train_p, test_p = map(int, s.split('-'))
        if train_p + test_p != 100:
            print(f"Invalid split {s}, must sum to 100. Skipping.")
            continue
        splits.append(test_p / 100)
        split_labels.append(s)
    except ValueError:
        print(f"Skipping invalid format: {s}")

# -------- LOAD & ENCODE DATASET --------
data = pd.read_csv(dataset_name)

# Encoding categorical text data (like 'g9', 'Y', 'N') into numbers
encoder = LabelEncoder()
for col in data.columns:
    data[col] = encoder.fit_transform(data[col])

print("\nColumns in dataset:", list(data.columns))
target_col = input("Enter target column name: ")

X = data.drop(columns=[target_col])
y = data[target_col]

# Check if it's binary classification
is_binary = len(pd.unique(y)) == 2
results = []

# -------- TRAIN & EVALUATE --------
for i in range(len(splits)):
    label = split_labels[i]
    test_size = splits[i]

    print(f"\n--- Processing Split: {label} ---")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=42
    )

    model = RandomForestClassifier(n_estimators=n_trees, random_state=42)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    # Core Metrics
    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred, average='weighted', zero_division=0)
    rec = recall_score(y_test, y_pred, average='weighted', zero_division=0)
    f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)

    # Confusion Matrix
    # Using labels=[0, 1] ensures we always get a 2x2 matrix for binary tasks
    cm = confusion_matrix(y_test, y_pred, labels=[0, 1] if is_binary else None)

    print("Confusion Matrix:")
    print(cm)

    # Print TN, FP, FN, TP clearly
    if is_binary:
        tn, fp, fn, tp = cm.ravel()
        print(f"TN: {tn}  FP: {fp}")
        print(f"FN: {fn}  TP: {tp}")

    results.append([label, acc, prec, rec, f1])

# -------- FINAL DISPLAY --------
print("\n\n===== Performance Table =====")
print("{:<10} {:<10} {:<10} {:<10} {:<10}".format("Split", "Accuracy", "Precision", "Recall", "F1 Score"))
for row in results:
    print("{:<10} {:.4f} {:.4f} {:.4f} {:.4f}".format(*row))
