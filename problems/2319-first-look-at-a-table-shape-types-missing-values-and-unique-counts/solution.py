import pandas as pd


def first_look(df):
    """Return (shape, summary) where summary has one row per column of df

    ."""
    summary =pd.DataFrame({
        'column':df.columns,
        'dtype':df.dtypes.astype(str).values,
        'missing':df.isna().sum().values,
        'unique':df.nunique(dropna = True).values,
    })

    return df.shape , summary
    pass
