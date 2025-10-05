import pandas as pd

def eda_plant1():
    # Load cleaned datasets
    gen_df = pd.read_csv('cleaned_gen_df1.csv')
    weather_df = pd.read_csv('cleaned_weather_df1.csv')
    gen_dff = pd.read_csv('cleaned_gen_df2.csv')
    weather_dff = pd.read_csv('cleaned_weather_df2.csv')
    
    form =input("Enter a number: 1 or 2 ")

    if form == 1:
        print("\n====== Generation Data Summary Statistics ======")
        print(gen_df.describe())

        print("\n====== Generation Data Median ======")
        print(gen_df.median(numeric_only=True))

        print("\n====== Generation Data Mode ======")
        print(gen_df.mode(numeric_only=True))
    
        print("\n====== Correlation in Generation Data ======")
        print(gen_df.corr(numeric_only=True))

        print("\n====== Weather Data Summary Statistics ======")
        print(weather_df.describe())

        print("\n====== Weather Data Median ======")
        print(weather_df.median(numeric_only=True))

        print("\n====== Weather Data Mode ======")
        print(weather_df.mode(numeric_only=True))

        print("\n====== Correlation in Weather Data ======")
        print(weather_df.corr(numeric_only=True))
    
    
    elif form == 2:
    
        print("\n====== Generation Data Summary Statistics ======")
        print(gen_dff.describe())

        print("\n====== Generation Data Median ======")
        print(gen_dff.median(numeric_only=True))

        print("\n====== Generation Data Mode ======")
        print(gen_dff.mode(numeric_only=True))

        print("\n====== Weather Data Summary Statistics ======")
        print(weather_dff.describe())

        print("\n====== Weather Data Median ======")
        print(weather_dff.median(numeric_only=True))

        print("\n====== Weather Data Mode ======")
        print(weather_dff.mode(numeric_only=True))

        print("\n====== Correlation in Generation Data ======")
        print(gen_dff.corr(numeric_only=True))

        print("\n====== Correlation in Weather Data ======")
        print(weather_dff.corr(numeric_only=True))
        
    else :
        print ("erro no file")    

if __name__ == "__main__":
    eda_plant1()
