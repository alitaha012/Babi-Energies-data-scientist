import pandas as pd

def prepare_plant1_data():
    # Load the CSV files
    gen_df1 = pd.read_csv('Plant_1_Generation_Data.csv')
    weather_df1 = pd.read_csv('Plant_1_Weather_Sensor_Data.csv')
    gen_df2 = pd.read_csv('Plant_2_Generation_Data.csv')
    weather_df2 = pd.read_csv('Plant_2_Weather_Sensor_Data.csv')
    
    pd.set_option('display.max_rows', None)
    pd.set_option('display.max_columns', None)
    
    # Drop duplicates
    gen_df1.drop_duplicates(inplace=True)
    weather_df1.drop_duplicates(inplace=True)
    gen_df2.drop_duplicates(inplace=True)
    weather_df2.drop_duplicates(inplace=True)
    
    # Drop missing values
    gen_df1.dropna(inplace=True)
    weather_df1.dropna(inplace=True)
    gen_df2.dropna(inplace=True)
    weather_df2.dropna(inplace=True)
    
    # Convert datetime columns
    gen_df1['DATE_TIME'] = pd.to_datetime(gen_df1['DATE_TIME'], dayfirst=True)
    weather_df1['DATE_TIME'] = pd.to_datetime(weather_df1['DATE_TIME'])
    gen_df2['DATE_TIME'] = pd.to_datetime(gen_df2['DATE_TIME'], dayfirst=True)
    weather_df2['DATE_TIME'] = pd.to_datetime(weather_df2['DATE_TIME'])
    
    # Rename columns 
    gen_df1.rename(columns={
        'DATE_TIME': 'datetime',
        'PLANT_ID': 'plant_id',
        'SOURCE_KEY': 'source_key',
        'DC_POWER': 'dc_power',
        'AC_POWER': 'ac_power',
        'DAILY_YIELD': 'daily_yield',
        'TOTAL_YIELD': 'total_yield'
    }, inplace=True)

    weather_df1.rename(columns={
        'DATE_TIME': 'datetime',
        'PLANT_ID': 'plant_id',
        'SOURCE_KEY': 'source_key',
        'AMBIENT_TEMPERATURE': 'ambient_temp',
        'MODULE_TEMPERATURE': 'module_temp',
        'IRRADIATION': 'irradiation'
    }, inplace=True)
    
    gen_df2.rename(columns={
        'DATE_TIME': 'datetime',
        'PLANT_ID': 'plant_id',
        'SOURCE_KEY': 'source_key',
        'DC_POWER': 'dc_power',
        'AC_POWER': 'ac_power',
        'DAILY_YIELD': 'daily_yield',
        'TOTAL_YIELD': 'total_yield'
    }, inplace=True)

    weather_df2.rename(columns={
        'DATE_TIME': 'datetime',
        'PLANT_ID': 'plant_id',
        'SOURCE_KEY': 'source_key',
        'AMBIENT_TEMPERATURE': 'ambient_temp',
        'MODULE_TEMPERATURE': 'module_temp',
        'IRRADIATION': 'irradiation'
    }, inplace=True)
    
    # Sorted the datasets
    gen_df1 = gen_df1.sort_values("datetime")
    weather_df1 = weather_df1.sort_values("datetime")
    gen_df2 = gen_df2.sort_values("datetime")
    weather_df2 = weather_df2.sort_values("datetime")
    
    
    # Delet the colonnu 'plant_id'
    if 'plant_id' in gen_df1.columns:
     gen_df1 = gen_df1.drop(columns=['plant_id'])
    if 'plant_id' in weather_df1.columns:
     weather_df1 = weather_df1.drop(columns=['plant_id'])
    if 'plant_id' in gen_df2.columns:
     gen_df2 = gen_df2.drop(columns=['plant_id'])
    if 'plant_id' in weather_df2.columns:
     weather_df2 = weather_df2.drop(columns=['plant_id'])
     
    # Change the sorted of colunne
    source_key_col = gen_df1.pop('source_key')  # Remove column and store
    gen_df1.insert(0, 'source_key', source_key_col)  # Insert at position 0
    #datetime_col = gen_df1.pop('datetime')
    #gen_df1.insert(1, 'datetime', datetime_col)
     
    source_key_col = weather_df1.pop('source_key')  # Remove column and store
    weather_df1.insert(0, 'source_key', source_key_col)  # Insert at position 0
    #datetime_col = gen_df1.pop('datetime')
    #weather_df1.insert(1, 'datetime', datetime_col)
    
    source_key_col = gen_df2.pop('source_key')  
    gen_df2.insert(0, 'source_key', source_key_col)
    
    source_key_col = weather_df2.pop('source_key')  
    weather_df2.insert(0, 'source_key', source_key_col)
    
    
    
    # Save the cleaned dataset
    gen_df1.to_csv('cleaned_gen_df1.csv', index=False)
    print("Cleaned gen_df1 saved as 'cleaned_gen_df1.csv'")
    weather_df1.to_csv('cleaned_weather_df1.csv', index=False)
    print("Cleaned weather_df1 saved as 'cleaned_weather_df1.csv'")
    #print(gen_df1.head())
    gen_df2.to_csv('cleaned_gen_df2.csv', index=False)
    print("Cleaned gen_df2 saved as 'cleaned_gen_df2.csv'")
    weather_df2.to_csv('cleaned_weather_df2.csv', index=False)
    print("Cleaned weather_df2 saved as 'cleaned_weather_df2.csv'")

if __name__ == "__main__":
    prepare_plant1_data()
