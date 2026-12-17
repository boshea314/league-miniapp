from dotenv import load_dotenv
import os
from mssql_python import connect
import pandas as pd
import streamlit as st
import plotly.express as px

# Connect to DB
load_dotenv()
SQL_Pword = os.getenv('SQL_PASSWORD')
conn = connect(f"Server=localhost;Database=league;UID=sa;PWD={SQL_Pword};Encrypt=yes;TrustServerCertificate=yes")
cursor = conn.cursor()

# SQL Queries
#Summary DF, 1 row per player
cursor.execute("SELECT * FROM analytics.fct_player_summary")
summaryRows = cursor.fetchall()
summaryCols = [col[0] for col in cursor.description]
summaryDf = pd.DataFrame(summaryRows, columns=summaryCols)
summaryDf = summaryDf.drop(columns=['puuid'])

#Individual game DF, multiple rows of games per player, but 1 row per match regardless of tracked players
cursor.execute("SELECT * FROM analytics.fct_player_matches")
matchRows = cursor.fetchall()
matchCols = [col[0] for col in cursor.description]
matchDf = pd.DataFrame(matchRows, columns = matchCols).sort_values(by = 'game_start')



# Metric options for the dropdowns
SumMetricList = ['win_rate', 'avg_KDA', 'avg_dmg_per_min', 'avg_CS_per_min']
MatchMetricList = ['KDA', 'dmg_per_min', 'CS_per_min']
playerList = [summaryDf['game_name'].unique().tolist()]

# Chart definitions: build and return figures
def create_bar_chart(df, metric):
    fig = px.bar(
        df,
        x='game_name',
        y=metric,
        title=f'{metric} by Player',
        labels={'game_name': 'Player'},
    )
    return fig

def players_compare_chart(df, metric):
    df = df.groupby('game_name').tail(20).copy()

    df['GameNumber'] = df.groupby('game_name').cumcount() + 1

    df['rolling_mean'] = (
        df.groupby('game_name', group_keys=False)[metric].transform(
        lambda s: s.rolling(window=5, min_periods=1).mean())
    )


    fig = px.line(
        df,
        x = 'GameNumber',
        y = 'rolling_mean',
        color = 'game_name',
        title = f'Average {metric} over time',
        labels={'rolling_mean': f'{metric} (5 game avg)', 'GameNumber': 'Game', 'game_name': 'Player'}
    )

    return fig
"""
def create_trend_chart(df, player):
    fig = px.line(
        df,
        x = {player},
        y = 
    )
"""
# Streamlit app display
st.title("League of Legends Player Summary")
st.write("Match Summary")
st.dataframe(summaryDf)

barMetric = st.selectbox("Metric", SumMetricList)
st.plotly_chart(create_bar_chart(summaryDf, barMetric))

playerTrendMetric = st.selectbox("Metric", MatchMetricList)
st.plotly_chart(players_compare_chart(matchDf, playerTrendMetric))