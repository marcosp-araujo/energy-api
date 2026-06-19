#%%

from src import api, data

if __name__ == "__main__":
    start_str = None
    end_str = None
    table_name = "generation_clean"
    country_code = 'BE'  # Belgium

    df_actual, df_forecast = api.get_data(start_str=start_str, 
                                                  end_str=end_str, 
                                                  country_code=country_code)

    df_actual_clean = data.preprocessing(df_actual, country_code=country_code)

    #%%

    df_selected_new_data = data.select_new_data(df_actual_clean, 
                                                table_name=table_name)

    #%% Data ingestion into the database
    data.ingest_deltalake(df_actual_clean,
                          table_name=table_name,
                          mode="append")
    

    #%%


