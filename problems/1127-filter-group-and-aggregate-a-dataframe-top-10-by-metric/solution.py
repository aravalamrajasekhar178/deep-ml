import pandas as pd

def solution(df):
    df=df[df['status']=='completed']
    result=df.groupby('region',as_index=False)['amount'].sum().nlargest(10,'amount').reset_index(drop=True) 
    return result[['region','amount']]
    pass