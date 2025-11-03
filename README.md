-----------------Steps to Create dashboard--------------------------
Los Angeles Dashborad  – Three Main Steps

Step 1: Data Collection
We started our project by downloading the crime dataset from Kaggle. After exploring the data, 
we realized that weather information could also be useful to understand the relationship between temperature and crime.
 So, we wrote a Python API script to collect weather data and combined it with the crime dataset.

Step 2: Data Analysis and KPI Creation
Next, we cleaned and prepared the data for analysis. Then we created several KPIs to measure important insights,
 such as crime trends, the most common crime types, and how weather conditions might affect crime rates.

Step 3: Data Visualization
Finally, we visualized our findings using Power BI. We designed dashboards that show key patterns and correlations between weather and crime, making it easier to understand and communicate the results.

-----------------------------------------------------------------------

---- You can download crimes.csv file in kaggle.com ----------------------


---- How to get temperature data ----------

-----To get los angeles Temp  just run it in your cmd ------ python Get_la_temp.py ------- and enter your start date and end date 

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

  station_id: str = "USW00023174"  Los Angeles Station 

 To get information you can READ ncei.noaa.gov  API V1 / Document
