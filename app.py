import streamlit as st
import pandas as pd
st.title("Spain Playlist Lifecycle Dashboard")

@st.cache_data
def load_data():
    df = pd.read_csv(r"C:\Users\mssye\Downloads\Atlantic_Spain.csv")
    df['date'] = pd.to_datetime(df['date'])
    return df
df = load_data()

st.sidebar.header("Filters")

start_date = st.sidebar.date_input("Start Date", df['date'].min())
end_date = st.sidebar.date_input("End Date", df['date'].max())

explicit_filter = st.sidebar.selectbox("Explicit Content", ["All", True, False])
album_filter = st.sidebar.selectbox("Album Type", ["All"] + list(df['album_type'].unique()))

filtered = df[(df['date'] >= pd.to_datetime(start_date)) &
              (df['date'] <= pd.to_datetime(end_date))]

if explicit_filter != "All":
    filtered = filtered[filtered['is_explicit'] == explicit_filter]

if album_filter != "All":
    filtered = filtered[filtered['album_type'] == album_filter]

lifecycle = filtered.groupby(['song','artist']).agg(
    total_days=('date','nunique'),
    peak_position=('position','min')
).reset_index()
st.metric("Avg Days on Playlist", round(lifecycle['total_days'].mean(),2))
st.metric("Best Peak Position", lifecycle['peak_position'].min())
st.subheader("Lifespan Distribution")
st.bar_chart(lifecycle['total_days'])

st.subheader("Peak Position Distribution")
st.bar_chart(lifecycle['peak_position'])
st.subheader("Playlist Churn")

entries = []
dates = sorted(filtered['date'].unique())

for i in range(1, len(dates)):
    prev = set(filtered[filtered['date']==dates[i-1]]['song'])
    curr = set(filtered[filtered['date']==dates[i]]['song'])
    entries.append(len(curr - prev))

churn_df = pd.DataFrame({
    'date': dates[1:],
    'entries': entries
})

st.line_chart(churn_df.set_index('date'))

st.subheader("Top Songs by Longevity")
st.dataframe(lifecycle.sort_values('total_days', ascending=False).head(10))
