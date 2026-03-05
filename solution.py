import pandas as pd
import re


def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    """    
    A new DataFrame with the virtual column added or an empty DataFrame if validation fails
    """
    #validate new_column name 
    if not re.match(r'^[a-zA-Z_]+$', new_column):
        return pd.DataFrame()
    
    #strip leading/trailing spaces from role
    role = role.strip()
    
    #validate that role contains only valid characters
    if not re.match(r'^[a-zA-Z_+\-*\s]+$', role):
        return pd.DataFrame()
    
    #extract all column names from the role expression
    column_pattern = r'[a-zA-Z_]+'
    columns_in_role = re.findall(column_pattern, role)
    
    #check if all referenced columns exist in the DataFrame
    for col in columns_in_role:
        if col not in df.columns:
            return pd.DataFrame()
 
    try:
        local_vars = {col: df[col] for col in df.columns}
        result = eval(role, {"__builtins__": {}}, local_vars)
        df_result = df.copy()
        df_result[new_column] = result
        return df_result
    except Exception:
        return pd.DataFrame()
