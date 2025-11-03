import requests
import pandas as pd
from datetime import datetime
import io

def download_temperature_data(start_date: str, end_date: str, 
                              station_id: str = "USW00023174", #los Angeles station
                              output_file: str = "los_angeles_temperature.csv"):


    base_url = "https://www.ncei.noaa.gov/access/services/data/v1"






    params = {
        "dataset": "daily-summaries",
        "stations": station_id,
        "startDate": start_date,
        "endDate": end_date,
        "dataTypes": "TMAX,TMIN,TAVG",
        "units": "metric",  
        "format": "csv",
        "daily" : ["weathercode"],
        "timezone":"America/Los_Angeles"
    }

    print(f"🔄  Downloading {start_date} to {end_date} ...")


    response = requests.get(base_url, params=params)

    

    if response.status_code != 200:
        raise Exception(f"❌ Error geting data ({response.status_code}): {response.text}")

    csv_data_string = response.text


    df = pd.read_csv(io.StringIO(csv_data_string))

    df.to_csv(output_file, index=False, encoding='utf-8')

    print(".... ✅ Download completed Enjoy it ! ... ")

    return df



start_date =str(input("Input your Start date - (like this yyyy-mm-dd) :\n"))
end_date = str(input("Input your End date - (like this yyyy-mm-dd) :\n"))

download_temperature_data(start_date,end_date)