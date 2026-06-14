import datetime
import pandas as pd

def date_interval(start_str: str = None, end_str: str = None):
    ''' Returns the start and end dates for the API call in the required format.
        If the start and end dates are provided as arguments, they are used. 
        Otherwise, the function calculates yesterday's and 
        tomorrow's dates and returns them.
    '''

    if start_str and end_str:
        start = pd.Timestamp(start_str, tz='Europe/Brussels')
        end = pd.Timestamp(end_str, tz='Europe/Brussels')
    else:
        # Getting today's and yesterday´s dates
        today_date = datetime.date.today()
        yesterday = today_date - datetime.timedelta(days=1)
    
        start = pd.Timestamp(yesterday, tz='Europe/Brussels')
        end = pd.Timestamp(today_date, tz='Europe/Brussels')
        
    print("Using the following date interval for the API call:")
    print(f"Start date: {start.strftime('%Y-%B-%d %H:%M')}")
    print(f"End date: {end.strftime('%Y-%B-%d %H:%M')}")

    return start, end