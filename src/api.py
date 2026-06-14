import os
from dotenv import load_dotenv
from entsoe import EntsoePandasClient
from src.dates import date_interval

def get_data(start_str = None, end_str = None, country_code = 'BE'):
    ''' Gets the intraday wind and solar forecast for Belgium for a specific date range.'''
    
    start, end = date_interval(start_str = start_str, end_str = end_str)

    # API request
    load_dotenv(".env")
    token = os.environ.get("token")
    client = EntsoePandasClient(api_key=token)
    df_forecast = client.query_intraday_wind_and_solar_forecast(country_code, 
                                                       start=start, 
                                                       end=end, 
                                                       psr_type=None)
    # Getting the actual data
    df_actual = client.query_generation(country_code, 
                                        start=start, 
                                        end=end, 
                                        psr_type=None)
        
    return df_actual, df_forecast
