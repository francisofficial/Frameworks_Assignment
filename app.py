import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Load dataset (use cleaned version)
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv")
    df = df.dropna(subset=['publish_time']).copy()
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))
    return df

df_clean = load_data()

# Streamlit UI
st.title("📊 CORD-19 Data Explorer")
st.write("Explore COVID-19 research papers from the CORD-19 dataset.")

# Interactive year filter
year_min, year_max = int(df_clean['year'].min()), int(df_clean['year'].max())
year_range = st.slider("Select year range:", year_min, year_max, (2019, 2021))

filtered = df_clean[(df_clean['year'] >= year_range[0]) & (df_clean['year'] <= year_range[1])]

# Show sample data
st.subheader("Sample Data")
st.dataframe(filtered.head(10))

# Publications by Year
st.subheader("Publications by Year")
year_counts = filtered['year'].value_counts().sort_index()
fig, ax = plt.subplots(figsize=(8,4))
sns.lineplot(x=year_counts.index, y=year_counts.values, marker='o', ax=ax)
ax.set_title("Publications by Year")
st.pyplot(fig)

# Top Journals
st.subheader("Top Journals")
top_journals = filtered['journal'].value_counts().head(10)
fig, ax = plt.subplots(figsize=(8,4))
sns.barplot(y=top_journals.index, x=top_journals.values, palette="viridis", ax=ax)
ax.set_title("Top Journals Publishing Research")
st.pyplot(fig)

# Word Cloud of Titles
st.subheader("Word Cloud of Titles")
text = " ".join(filtered['title'].dropna().astype(str))
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
fig, ax = plt.subplots(figsize=(10,5))
ax.imshow(wordcloud, interpolation='bilinear')
ax.axis("off")
st.pyplot(fig)

# Source distribution
st.subheader("Distribution by Source")
fig, ax = plt.subplots(figsize=(6,4))
filtered['source_x'].value_counts().plot(kind='bar', color='skyblue', ax=ax)
ax.set_title("Source Distribution")
st.pyplot(fig)
