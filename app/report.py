from dotenv import load_dotenv
import os
import requests
from mssql_python import connect
import time
import pandas as pd
import streamlit as st
import plotly.express as px

#Connect to DB
load_dotenv()
SQL_Pword = os.getenv('SQL_PASSWORD')
conn = connect(f"Server=localhost;Database=league;UID=sa;PWD={SQL_Pword};Encrypt=yes;TrustServerCertificate=yes")
cursor = conn.cursor()


#SQL Queries 
cursor.execute("SELECT * From analytics.fct_player_summary")
summaryRows = cursor.fetchall()
summaryCols= [col[0] for col in cursor.description]
summaryDf = pd.DataFrame(summaryRows, columns = summaryCols)
summaryDf = summaryDf.drop(columns = ['puuid'])


WRPlot = px.bar(summaryDf, x='game_name', y='win_rate', title = 'Win Rate by Player', labels={'game_name': 'Game Name', 'win_rate': 'Win Rate'})




#Streamlit app writing
st.title("League of Legends Player Summary")
st.write("Match Summary")
st.dataframe(summaryDf)
st.plotly_chart(WRPlot)


