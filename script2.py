"""Script to load a toy dataset from a CSV file using pandas."""

import pandas as pd


def load_toy_dataset(file_path):
    """
    Load a toy dataset from a CSV file.

    Parameters:
        file_path (str): The path to the CSV file.

    Returns:
        pd.DataFrame: The loaded dataset as a pandas DataFrame.
    """
    data = pd.read_csv(file_path)
    print("Dataset loaded successfully!")
    return data


# Example usage
if __name__ == "__main__":
    filepath = "toy_dataset.csv"  # Replace with your CSV file path
    dataset = load_toy_dataset(filepath)
    if dataset is not None:
        print(dataset.head())
