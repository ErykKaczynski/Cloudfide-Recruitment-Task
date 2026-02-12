import pandas as pd

data = {
    'fruit': ['apple', 'banana', 'orange', 'kiwi', 'apple', 'banana', 'apple'],
    'region': ['North', 'North', 'South', 'South', 'North', 'South', 'North'],
    'quantity': [10, 5, 6, 8, 2, 4, 3],
    'price' : [1.2, 0.5, 1.5, 2, 1.2, 0.5, 1.2]
}

df = pd.DataFrame(data)

def add_virtual_column(df , role, new_column_name):
    try:
        column_name_copy = new_column_name
        if column_name_copy.replace("_","").isalpha() == False:
            return pd.DataFrame()
        copy_df = df.copy()
        copy_df[new_column_name] = copy_df.eval(role)
        return copy_df
    except:
        return pd.DataFrame()
