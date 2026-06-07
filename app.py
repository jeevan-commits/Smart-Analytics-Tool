import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Smart Analytics Tool", layout="wide")

st.title("📊 Smart Analytics Tool")
st.write("Upload a CSV file and analyze your dataset.")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.subheader("Dataset Information")
    st.write("Rows:", df.shape[0])
    st.write("Columns:", df.shape[1])

    st.subheader("Missing Value Analysis")
    missing = df.isnull().sum()
    st.write(missing)

    st.subheader("Statistical Summary")
    st.dataframe(df.describe())

    numeric_cols = df.select_dtypes(include="number").columns

    if len(numeric_cols) >= 2:

        st.subheader("Visualization 1 - Histogram")

        col1 = st.selectbox(
            "Select Column for Histogram",
            numeric_cols
        )

        fig1 = px.histogram(df, x=col1)
        st.plotly_chart(fig1)

        st.subheader("Visualization 2 - Scatter Plot")

        x_col = st.selectbox(
            "Select X Axis",
            numeric_cols,
            key="x"
        )

        y_col = st.selectbox(
            "Select Y Axis",
            numeric_cols,
            key="y"
        )

        fig2 = px.scatter(df, x=x_col, y=y_col)
        st.plotly_chart(fig2)

        st.subheader("Visualization 3 - Box Plot")

        box_col = st.selectbox(
            "Select Column for Box Plot",
            numeric_cols,
            key="box"
        )

        fig3 = px.box(df, y=box_col)
        st.plotly_chart(fig3)

    else:
        st.warning(
            "Dataset should contain at least 2 numeric columns."
        )