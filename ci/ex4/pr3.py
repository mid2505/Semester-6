import csv
from collections import Counter
import math
import random

def read_data(filename, sample_size=None):
    try:
        with open(filename, 'r') as file:
            csv_reader = csv.DictReader(file)
            data = list(csv_reader)
        
        # If sample_size is specified and data has more rows, randomly sample
        if sample_size and len(data) > sample_size:
            print(f"\nTotal rows in file: {len(data)}")
            data = random.sample(data, sample_size)
            print(f"Randomly selected {sample_size} rows for analysis")
        
        return data
    except Exception as e:
        print(f"Error reading file: {e}")
        return None

def print_sampled_data(data):
    """Print all randomly selected data in a formatted table"""
    if not data:
        print("No data to display!")
        return
    
    # Get column names
    columns = list(data[0].keys())
    
    # Calculate column widths
    col_widths = {col: len(col) for col in columns}
    for row in data:
        for col in columns:
            col_widths[col] = max(col_widths[col], len(str(row[col])))
    
    # Print header
    print("\n" + "="*100)
    print("RANDOMLY SELECTED DATA")
    print("="*100)
    
    # Print column headers
    header = " | ".join(col.ljust(col_widths[col]) for col in columns)
    print(header)
    print("-" * len(header))
    
    # Print each row
    for i, row in enumerate(data, 1):
        row_str = " | ".join(str(row[col]).ljust(col_widths[col]) for col in columns)
        print(f"{row_str}")
    
    print("="*100)
    print(f"Total rows displayed: {len(data)}\n")

def get_column_values(data, column):
    return [row[column] for row in data]

def get_unique_values(data, column):
    values = get_column_values(data, column)
    return list(set(values))

def filter_data(data, column, value):
    return [row for row in data if row[column] == value]

def entropy_before_split(data, target_column):
    target_values = get_column_values(data, target_column)
    total_count = len(target_values)
    value_counts = Counter(target_values)
    entropy = 0.0
    print(f"\nEntropy Before Split (for {target_column}):")
    print(f"Total samples: {total_count}")
    for value, count in value_counts.items():
        probability = count / total_count
        if probability > 0:
            entropy -= probability * math.log2(probability)
        print(f"  Class '{value}': {count} samples, probability = {probability:.4f},log2(probability) = {math.log2(probability)}")
    print(f"Total Entropy = {entropy:.4f}")
    return entropy

def entropy_after_split(data, attribute, target_column):
    total_count = len(data)
    attribute_values = get_unique_values(data, attribute)
    weighted_entropy = 0.0
    print(f"\nEntropy After Split on '{attribute}':")
    for value in attribute_values:
        subset = filter_data(data, attribute, value)
        subset_count = len(subset)
        weight = subset_count / total_count
        target_values = get_column_values(subset, target_column)
        target_counts = Counter(target_values)
        subset_entropy = 0.0
        print(f"\n  Value '{value}': {subset_count} samples (weight = {weight:.4f})")
        for target_value, count in target_counts.items():
            probability = count / subset_count
            if probability > 0:
                subset_entropy -= probability * math.log2(probability)
            print(f"    Class '{target_value}': {count} samples, probability = {probability:.4f}, log2(probability) = {math.log2(probability)}")
        print(f"    Subset Entropy = {subset_entropy:.4f}")
        weighted_entropy += weight * subset_entropy
    print(f"\nWeighted Entropy for '{attribute}' = {weighted_entropy:.4f}")
    return weighted_entropy

def information_gain(data, attribute, target_column):
    print(f"\n{'='*60}")
    print(f"Calculating Information Gain for Attribute: '{attribute}'")
    print(f"{'='*60}")
    entropy_parent = entropy_before_split(data, target_column)
    entropy_children = entropy_after_split(data, attribute, target_column)
    info_gain = entropy_parent - entropy_children
    print(f"\nInformation Gain for '{attribute}' = {entropy_parent:.4f} - {entropy_children:.4f} = {info_gain:.4f}")
    print(f"{'='*60}\n")
    return info_gain

def find_root_node(data, target_column):
    # Get all column names from the first row (dictionary keys)
    attributes = [col for col in data[0].keys() if col != target_column]
    print("\n" + "="*70)
    print("FINDING ROOT NODE FOR DECISION TREE")
    print("="*70)
    print(f"\nTarget Column: {target_column}")
    print(f"Attributes to evaluate: {attributes}")
    print(f"Total samples: {len(data)}")
    info_gains = {}
    for attribute in attributes:
        ig = information_gain(data, attribute, target_column)
        info_gains[attribute] = ig
    root_node = max(info_gains, key=info_gains.get)
    print("\n" + "="*70)
    print("SUMMARY - INFORMATION GAIN FOR ALL ATTRIBUTES")
    print("="*70)
    sorted_gains = sorted(info_gains.items(), key=lambda x: x[1], reverse=True)
    for i, (attr, gain) in enumerate(sorted_gains, 1):
        marker = " <-- ROOT NODE" if attr == root_node else ""
        print(f"{i}. {attr}: {gain:.4f}{marker}")
    print("\n" + "="*70)
    print(f"ROOT NODE SELECTED: '{root_node}' with Information Gain = {info_gains[root_node]:.4f}")
    print("="*70 + "\n")
    return root_node, info_gains

def main():
    filename = input("Enter the input CSV filename: ").strip()
    if not filename:
        filename = "data.csv"
    
    # Ask user if they want to sample data
    sample_input = input("Enter sample data size: ").strip()
    if sample_input == "":
        sample_size = 50  # Default to 50
    elif sample_input.lower() == 'all':
        sample_size = None
    else:
        try:
            sample_size = int(sample_input)
        except ValueError:
            print("Invalid input. Using default sample size of 50.")
            sample_size = 50
    
    print(f"\nReading data from '{filename}'...")
    data = read_data(filename, sample_size)
    
    if data is None:
        return
    if len(data) == 0:
        print("Error: No data found in file!")
        return
    
    print("\nData loaded successfully!")
    print(f"\nTotal rows in sample: {len(data)}")
    
    print_sampled_data(data)
    
    print(f"\nColumns in dataset: {list(data[0].keys())}")
    target_column = input("\nEnter the target column name (class/label column): ").strip()
    if target_column not in data[0].keys():
        print(f"Error: Column '{target_column}' not found in dataset!")
        return
    
    root_node, info_gains = find_root_node(data, target_column)
    
if __name__ == "__main__":
    main()
