from datamedic.ingestion import load_dataset


def main():
    try:
        df = load_dataset("data/raw/employees.csv")

        print("Dataset loaded successfully!")
        print(f"Rows: {df.shape[0]}")
        print(f"Columns: {df.shape[1]}")
        print(f"Column names: {df.columns.tolist()}")
        print(f"Missing values: {df.isna().sum().sum()}")
        print(f"Memory usage: {df.memory_usage(deep=True).sum()} bytes")

    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()