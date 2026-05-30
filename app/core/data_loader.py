import pandas as pd
from pathlib import Path

DATA_FILE = Path("app/data/Data.xlsx")


def load_data():
    fund_info_df = pd.read_excel(
        DATA_FILE,
        sheet_name="Fund Info"
    )

    fund_returns_df = pd.read_excel(
        DATA_FILE,
        sheet_name="Fund Returns"
    )

    factor_returns_df = pd.read_excel(
        DATA_FILE,
        sheet_name="Factor Returns"
    )

    returns_matrix = (
        fund_returns_df
        .pivot(
            index="date",
            columns="ticker",
            values="total_return"
        )
        .sort_index()
    )

    factor_matrix = (
        factor_returns_df
        .pivot(
            index="date",
            columns="index_ticker",
            values="total_return"
        )
        .sort_index()
    )

    return {
        "fund_info": fund_info_df,
        "returns_matrix": returns_matrix,
        "factor_matrix": factor_matrix,
    }