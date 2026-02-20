


import pandas as pd
import string
import re
import operator

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) ->pd.DataFrame:
    
    # setup 
    allowed_symbols=set(string.ascii_letters+r"_") # set of all allowed symbols for column names
    operators = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul
    }
    supported_operations=r'([+\-*])'


    # validation of column names
    for i in df.columns:
            if not set(i).issubset(allowed_symbols):
                  return pd.DataFrame([])
    if not set(new_column).issubset(allowed_symbols):
          return pd.DataFrame([])
    
    # validation of operation
    role=role.replace(" ","") #to get rid of any spaces
    role=re.split(supported_operations,role)
    if len(role)==1: #that means that none of the supported operations is present in role argument
          return pd.DataFrame([]) 
    
    # creating a new column
    
    c1=df[role[0]]
    c2=df[role[2]]
    df[new_column]=operators[role[1]](c1,c2)
    return df
    
        
    



