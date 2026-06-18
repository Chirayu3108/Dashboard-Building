import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("data/global_superstore.csv")

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Year"] = df["Order Date"].dt.year