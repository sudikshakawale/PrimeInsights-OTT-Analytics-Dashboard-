import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Amazon Prime Dashboard",
    page_icon="📺",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.main {
    background-color: #0b1020;
    color: white;
}

section[data-testid="stSidebar"] {
    background-color: #111827;
}

h1, h2, h3 {
    color: white;
}

.metric-card {
    background: linear-gradient(135deg,#111827,#1f2937);
    padding: 20px;
    border-radius: 18px;
    box-shadow: 0px 0px 10px rgba(0,255,255,0.2);
    text-align: center;
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------

df = pd.read_csv(r"C:\Users\Sudashu\Downloads\amazon_prime_titles.csv")

# Fill missing values
df.fillna("Unknown", inplace=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("🎯 Filters")

type_filter = st.sidebar.multiselect(
    "Select Type",
    options=df["type"].unique(),
    default=df["type"].unique()
)

country_filter = st.sidebar.multiselect(
    "Select Country",
    options=df["country"].unique()[:20],
    default=df["country"].unique()[:5]
)

filtered_df = df[
    (df["type"].isin(type_filter)) &
    (df["country"].isin(country_filter))
]

# ---------------- TITLE ----------------

st.title("📺 Amazon Prime Analytics Dashboard")
st.markdown("### Insights into Movies & TV Shows")

st.markdown("---")

# ---------------- KPI SECTION ----------------

movies = filtered_df[filtered_df["type"] == "Movie"].shape[0]
tvshows = filtered_df[filtered_df["type"] == "TV Show"].shape[0]
countries = filtered_df["country"].nunique()
genres = filtered_df["listed_in"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric("🎬 Movies", movies)
col2.metric("📺 TV Shows", tvshows)
col3.metric("🌍 Countries", countries)
col4.metric("🎭 Genres", genres)

st.markdown("---")

# ---------------- ROW 1 ----------------

col1, col2 = st.columns(2)

# PIE CHART
with col1:

    st.subheader("🎞 Content Distribution")

    pie_chart = px.pie(
        filtered_df,
        names='type',
        hole=0.6,
        color_discrete_sequence=['#00E5FF','#7C4DFF']
    )

    pie_chart.update_layout(
        paper_bgcolor="#0b1020",
        font_color="white"
    )

    st.plotly_chart(pie_chart, use_container_width=True)

# YEAR TREND
with col2:

    st.subheader("📈 Content Over Years")

    year_data = filtered_df['release_year'].value_counts().sort_index()

    line_chart = px.line(
        x=year_data.index,
        y=year_data.values,
        markers=True
    )

    line_chart.update_traces(line_color='#00E5FF')

    line_chart.update_layout(
        paper_bgcolor="#0b1020",
        plot_bgcolor="#0b1020",
        font_color="white",
        xaxis_title="Year",
        yaxis_title="Count"
    )

    st.plotly_chart(line_chart, use_container_width=True)

# ---------------- ROW 2 ----------------

col3, col4 = st.columns(2)

# TOP COUNTRIES
with col3:

    st.subheader("🌍 Top Countries")

    country_data = filtered_df["country"].value_counts().head(10)

    bar_chart = px.bar(
        x=country_data.values,
        y=country_data.index,
        orientation='h',
        color=country_data.values,
        color_continuous_scale='purples'
    )

    bar_chart.update_layout(
        paper_bgcolor="#0b1020",
        plot_bgcolor="#0b1020",
        font_color="white",
        xaxis_title="Count",
        yaxis_title="Country"
    )

    st.plotly_chart(bar_chart, use_container_width=True)

# RATINGS
with col4:

    st.subheader("⭐ Ratings Distribution")

    rating_data = filtered_df["rating"].value_counts().head(10)

    rating_chart = px.bar(
        x=rating_data.index,
        y=rating_data.values,
        color=rating_data.values,
        color_continuous_scale='blues'
    )

    rating_chart.update_layout(
        paper_bgcolor="#0b1020",
        plot_bgcolor="#0b1020",
        font_color="white",
        xaxis_title="Rating",
        yaxis_title="Count"
    )

    st.plotly_chart(rating_chart, use_container_width=True)

# ---------------- GENRES ----------------

st.subheader("🎭 Top Genres")

genre_data = filtered_df["listed_in"].value_counts().head(10)

genre_chart = px.bar(
    x=genre_data.values,
    y=genre_data.index,
    orientation='h',
    color=genre_data.values,
    color_continuous_scale='magma'
)

genre_chart.update_layout(
    paper_bgcolor="#0b1020",
    plot_bgcolor="#0b1020",
    font_color="white"
)

st.plotly_chart(genre_chart, use_container_width=True)

# ---------------- TABLE ----------------

st.subheader("📄 Dataset Preview")

st.dataframe(filtered_df.head(20))

# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown(
    """
    <center>
    <h4 style='color:white;'>
    Dashboard Created by Sudiksha Kawale 🚀
    </h4>
    </center>
    """,
    unsafe_allow_html=True
)