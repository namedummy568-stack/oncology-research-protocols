import pandas as pd
import numpy as np
from scipy import stats

def load_data(filepath):
    """Loads esophageal cancer data from a CSV file."""
    df = pd.read_csv(filepath)
    return df

def preprocess_data(df):
    """Performs basic preprocessing on the data."""
    df.columns = df.columns.str.lower().str.replace(' ', '_')
    df = df.dropna(subset=['patient_id', 'tumor_size'])
    return df

def detect_outliers(df, column, threshold=3):
    """Detects outliers in a specified column using Z-score."""
    z_scores = np.abs(stats.zscore(df[column]))
    outliers = df[z_scores > threshold]
    return outliers

def get_descriptive_statistics(df, column):
    """Calculates descriptive statistics for a given column."""
    return df[column].describe()

def analyze_esophageal_data(filepath):
    """Main function to load, preprocess, and analyze esophageal cancer data."""
    data = load_data(filepath)
    processed_data = preprocess_data(data)
    
    outliers = detect_outliers(processed_data, 'tumor_size')
    print(f"Detected {len(outliers)} outliers in 'tumor_size' column.")
    
    print("\nDescriptive statistics for 'tumor_size':")
    print(get_descriptive_statistics(processed_data, 'tumor_size'))
    
    print("Data loaded and preprocessed successfully.")
    print(f"Number of records after preprocessing: {len(processed_data)}")
    return processed_data

if __name__ == "__main__":
    # Example usage (assuming 'esophageal_data.csv' exists)
    # analysis_results = analyze_esophageal_data('esophageal_data.csv')
    print("Esophageal cancer data analysis script.")
