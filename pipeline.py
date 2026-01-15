import pandas as pd
from config import PARTNER_CONFIG


def standardize_dataframe(df, config):
    # Rename columns to standard names
    df = df.rename(columns=config["column_mapping"])

    # Standard transformations
    df["first_name"] = df["first_name"].str.title()
    df["last_name"] = df["last_name"].str.title()
    df["email"] = df["email"].str.lower()

    # Date to ISO format
    df["dob"] = pd.to_datetime(df["dob"], errors="coerce").dt.strftime("%Y-%m-%d")

    # Phone number formatting
    df["phone"] = (
        df["phone"]
        .astype(str)
        .str.replace(r"\D", "", regex=True)
        .str.replace(r"(\d{3})(\d{3})(\d{4})", r"\1-\2-\3", regex=True)
    )

    # Add partner code
    df["partner_code"] = config["partner_code"]

    return df


def process_partner(config):
    # Read file based on configuration
    df = pd.read_csv(
        config["file_path"],
        delimiter=config["delimiter"]
    )

    df = standardize_dataframe(df, config)

    # Basic validation
    df = df[df["external_id"].notna()]

    return df


def main():
    all_dfs = []

    for config in PARTNER_CONFIG.values():
        df = process_partner(config)
        all_dfs.append(df)

    final_df = pd.concat(all_dfs, ignore_index=True)
    final_df.to_csv("final_output.csv", index=False)

    print("Pipeline completed successfully")


if __name__ == "__main__":
    main()
