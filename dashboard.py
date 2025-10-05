
import pandas as pd
import streamlit as st
import os

st.title("DASHBOARD")

with st.sidebar:
    planet = st.selectbox("Select a planet:", ['1', '2'])
    st.write("Your work now in planet:", planet)

if planet == '1':
    options = ['gen_df', 'weather_df']
else:
    options = ['gen_dff', 'weather_dff']

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

gen_path_1 = os.path.join(BASE_DIR, 'cleaned_gen_df1.csv')
weather_path_1 = os.path.join(BASE_DIR, 'cleaned_weather_df1.csv')

gen_path_2 = os.path.join(BASE_DIR, 'cleaned_gen_df2.csv')
weather_path_2 = os.path.join(BASE_DIR, 'cleaned_weather_df2.csv')

if options == ['gen_df', 'weather_df']:
    df = pd.read_csv(gen_path_1)
    dff = pd.read_csv(weather_path_1)

    st.subheader("Data Preview")
    st.dataframe(df.head())
    st.dataframe(dff.head())

    max_value = df['daily_yield'].max()
    min_value = df['daily_yield'].min()
    st.write(f"**Max daily_yield:** {max_value}")
    st.write(f"**Min daily_yield:** {min_value}")

    st.line_chart(df[['ac_power', 'dc_power']])
elif options == ['gen_dff', 'weather_dff']:
    df = pd.read_csv(gen_path_2)
    dff = pd.read_csv(weather_path_2)

    st.subheader("Data Preview")
    st.dataframe(df.head())
    st.dataframe(dff.head())

    max_value = df['daily_yield'].max()
    min_value = df['daily_yield'].min()
    st.write(f"**Max daily_yield:** {max_value}")
    st.write(f"**Min daily_yield:** {min_value}")

    st.line_chart(df[['ac_power', 'dc_power']])
