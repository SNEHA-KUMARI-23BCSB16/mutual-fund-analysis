

import pandas as pd
import os



RAW_DATA_PATH = "../data/raw"

DATASETS = {
    "fund_master": "01_fund_master.csv",
    "nav_history": "02_nav_history.csv",
    "aum_by_fund_house": "03_aum_by_fund_house.csv",
    "monthly_sip": "04_monthly_sip_inflows.csv",
    "category_inflows": "05_category_inflows.csv",
    "folio_count": "06_industry_folio_count.csv",
    "scheme_performance": "07_scheme_performance.csv",
    "investor_txn": "08_investor_transactions.csv",
    "portfolio": "09_portfolio_holdings.csv",
    "benchmark": "10_benchmark_indices.csv"
}



def load_datasets():
    dataframes = {}

    print("\n Loading datasets...\n")

    for name, file in DATASETS.items():
        file_path = os.path.join(RAW_DATA_PATH, file)

        print("=" * 50)
        print(f"Dataset: {file}")
        print("=" * 50)

        try:
            df = pd.read_csv(file_path)
            dataframes[name] = df

            print("Shape:", df.shape)
            print("\nDtypes:\n", df.dtypes)
            print("\nHead:\n", df.head())

        except Exception as e:
            print(f"Error loading {file}: {e}")

    return dataframes




def data_quality_checks(dataframes):
    print("\n\nDATA QUALITY CHECKS\n")

    try:
        fund_master = dataframes["fund_master"]
        nav_history = dataframes["nav_history"]

        
        print("\nFund Master Exploration")

        print("Unique Fund Houses:", fund_master['fund_house'].nunique())
        print("Unique Categories:", fund_master['category'].unique())
        print("Unique Sub-Categories:", fund_master['sub_category'].unique())
        print("Risk Grades:", fund_master['risk_category'].unique())

        
        print("\nAMFI Code Validation")

        fm_codes = set(fund_master['amfi_code'])
        nav_codes = set(nav_history['amfi_code'])

        missing_codes = fm_codes - nav_codes

        if len(missing_codes) == 0:
            print("All AMFI codes in fund_master exist in nav_history")
        else:
            print(f"Missing AMFI codes in nav_history: {len(missing_codes)}")
            print(list(missing_codes)[:10])  # show sample

        
        print("\nNAV Validation")

        if (nav_history['nav'] <= 0).any():
            print("Found invalid NAV values (<= 0)")
        else:
            print("All NAV values are valid (> 0)")

        
        print("\nMissing Values Summary")

        for name, df in dataframes.items():
            missing = df.isnull().sum().sum()
            print(f"{name}: {missing} missing values")

    except Exception as e:
        print("Error in data quality checks:", e)




if __name__ == "__main__":
    print("Starting Data Ingestion Pipeline...\n")

    dataframes = load_datasets()

    data_quality_checks(dataframes)

    print("\nData Ingestion Completed Successfully!")

