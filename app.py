import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("metadata_cleaned_sample.csv", low_memory=False)

# Convert publish_time
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Title
st.title("CORD-19 Data Explorer")
st.write("Simple interactive exploration of COVID-19 research metadata")

# Year filter
year_range = st.slider(
    "Select year range", 
    int(df['year'].min()), 
    int(df['year'].max()), 
    (2019, 2020)
)
filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

st.subheader("Sample Data")
st.write(filtered[['title', 'authors', 'journal', 'publish_time']].head(20))

# Publications by year
st.subheader("Publications by Year")
year_counts = filtered['year'].value_counts().sort_index()
fig, ax = plt.subplots()
sns.barplot(x=year_counts.index, y=year_counts.values, ax=ax, color="blue")
ax.set_title("Publications by Year")
st.pyplot(fig)

# Top Journals
st.subheader("Top 10 Journals")
top_journals = filtered['journal'].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(y=top_journals.index, x=top_journals.values, ax=ax, color="green")
ax.set_title("Top Journals")
st.pyplot(fig)
