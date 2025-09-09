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
    try:
        data = pd.read_csv(file_path)
        print("Dataset loaded successfully!")
        return data
    except FileNotFoundError:
        print(f"Error: The file at '{file_path}' was not found.")
    except pd.errors.EmptyDataError:
        print("Error: The file is empty.")
    except pd.errors.ParserError:
        print("Error: The file could not be parsed.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# Example usage
if __name__ == "__main__":
    filepath = "toy_dataset.csv"  # Replace with your CSV file path
    dataset = load_toy_dataset(filepath)
    if dataset is not None:
        print(dataset.head())
