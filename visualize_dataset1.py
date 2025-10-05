import pandas as pd
import matplotlib.pyplot as plt


def visualize_data():
    # Load datasets
    gen_df = pd.read_csv('cleaned_gen_df1.csv')
    weather_df = pd.read_csv('cleaned_weather_df1.csv')
    
    
    # i choose the 
    #unit = gen_df['source_key'].unique()[0]
    #sample_df = gen_df[gen_df['source_key'] == unit]
    
    #plt.figure(figsize=(14, 8))
    #plt.plot(sample_df['datetime'], sample_df['ac_power_kw'], label='AC Power', color='blue')
    #plt.plot(sample_df['datetime'], sample_df['dc_power_kw'], label='DC Power', color='orange')
    #plt.title(f'Power over Time for Source {unit}', fontsize=14)
    #plt.xlabel('Time')
    #plt.ylabel('Power (kW)')
    #plt.legend()
    #plt.grid(True)
    #plt.tight_layout()
    #plt.show()
    
    
    
    #   "histograms for the mean (moyenne) of each generator per day"
    
    
    # Ensure datetime column is in proper format
    gen_df['datetime'] = pd.to_datetime(gen_df['datetime'])

    # Create a date column
    gen_df['date'] = gen_df['datetime'].dt.date

    # Group by generator (source_id) and date, then take the mean
    daily_means = gen_df.groupby(['source_key', 'date'])['ac_power_kw'].mean().reset_index()

    # Plot histogram for each generator
    generators = daily_means['source_key'].unique()

    for gen in generators:
        plt.figure(figsize=(8, 5))
        subset = daily_means[daily_means['source_key'] == gen]
        plt.hist(subset['ac_power_kw'], bins=20, edgecolor='black')
        plt.title(f"Histogram of Daily Mean Power - Generator {gen}")
        plt.xlabel("Daily Mean AC Power (kW)")
        plt.ylabel("Frequency")
        plt.grid(True, linestyle="--", alpha=0.6)
        plt.show()
    

    
    
if __name__ == "__main__":
     visualize_data()