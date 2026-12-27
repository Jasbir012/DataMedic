from datamedic.ingestion import load_dataset


def main():
    df = load_dataset("data/raw/employees.csv")


    print(f"Number of rows: {df.shape[0]}\n")

    print(df.head())
    print(f"\nDataset shape: {df.shape}")

    print(f"\nNumber of columns: {df.shape[1]}")

    print(f"\nDataset columns: {df.columns}")

    print(f"\nMissing values in each columns: \n{df.isnull().sum()}")

    print(f"\nMemory usage in bytes: \n\n{df.memory_usage(deep = True)}")


if __name__ == "__main__":
    main()