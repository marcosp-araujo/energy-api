
import config
import datetime
import pandas as pd
from deltalake.writer import write_deltalake
from deltalake import DeltaTable


def preprocessing(df:pd.DataFrame, country_code:str) -> pd.DataFrame:
    ''' Preprocesses data'''

    # Getting only selected columns
    df = df[config.generation_column]
    df = df.xs("Actual Aggregated", level=1, axis=1)

    # Adding country code column
    df['country_code '] = country_code

    # Setting timestamp column from index.
    df = df.reset_index()
    df = df.rename(columns={"index": "timestamp"})
    df['timestamp'] = df['timestamp'].dt.tz_localize(None)
    df = df.drop_duplicates(subset='timestamp')

    # Adding column to control data updating.
    df['updated_at'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return df

def ingest_deltalake(data:pd.DataFrame, 
                     table_name:str, 
                     mode="append") -> None:
    ''' Ingests data into the Delta Lake.'''

    storage_path = f"data/{table_name}"
    data = data.set_index('timestamp')
    write_deltalake(storage_path, data, mode=mode)
    print("Data ingested successfully into the Delta Lake.")

def get_current_datalake(table_name: str) -> pd.DataFrame:
    ''' Gets the current data from the Delta Lake.'''
    storage_path = f"data/{table_name}"
    df = DeltaTable(storage_path).to_pandas()
    
    return df

def select_new_data(new_data:pd.DataFrame, table_name:str) -> pd.DataFrame:
    ''' Selects only the new data that is not already in the database.'''

    current_db = get_current_datalake(table_name)

    selected_new_data = new_data[~new_data['timestamp'].isin(current_db['timestamp'])]

    print(f"Number of new records to be ingested: {selected_new_data.shape[0]}")
    
    return selected_new_data
