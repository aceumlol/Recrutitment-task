import pandas
import re

def add_virtual_column (df: pandas.DataFrame, role: str, new_column:str) -> pandas.DataFrame:
    valid_name = r'^[a-zA-Z_]+$'
    if not re.match(valid_name, new_column):
        return pandas.DataFrame([])
    
    operator = None
    if "+" in role:
        operator = "+"
    elif "*" in role:
        operator = "*"
    elif "-" in role:
        operator = "-"
    else:
        return pandas.DataFrame([])

    parts = role.split(operator)
    if len(parts) != 2:
        return pandas.DataFrame([])
    
    column1_name = parts[0].strip()
    column2_name = parts[1].strip()

    if not re.match(valid_name, column1_name) or not re.match (valid_name, column2_name):
        return pandas.DataFrame([])
    if column1_name not in df.columns or column2_name not in df.columns:
        return pandas.DataFrame([])
    
    result_df = df.copy()

    try:
        if operator == "+":
            result_df[new_column] = df[column1_name] + df[column2_name]
        elif operator == "*":
            result_df[new_column] = df[column1_name] * df[column2_name]
        elif operator == "-":
            result_df[new_column] = df[column1_name] - df[column2_name]
    except:
        return pandas.DataFrame([])
    return result_df
