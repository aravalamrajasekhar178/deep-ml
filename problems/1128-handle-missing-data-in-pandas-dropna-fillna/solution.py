import pandas as pd

def solution(df):
    df=df.loc[:,df.isnull().mean()<=0.5]
    df=df.loc[df.isnull().mean(axis=1)<=0.5] 
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col]=df[col].fillna(df[col].mean())  
        else:
            df[col]=df[col].fillna(df[col].mode().iloc[0])
    return df.reset_index(drop=True) 
    pass