import pandas as pd
import pydeck as pdk
import streamlit as st

st.title('Super Simple Title')
st.header('This is a header')
st.subheader('This is a subheader')
st.markdown('This is a _markdown_ text with *italic* and **bold** formatting.')

text = '''
00:00:00 | Overview
00:03:26 | Installation/Setup
00:04:40 | st.write() and Magic
00:10:25 | Streamlit Data Flow
00:14:35 | Text Elements
00:17:33 | Images
00:19:27 | Data Elements
00:23:00 | Chart Elements
00:25:13 | Form Elements
00:27:35 | Simple Form Example
00:39:16 | Advanced Form Example
00:42:00 | Session State
00:48:40 | Callbacks
01:00:22 | Layouts
01:05:06 | Advanced Widget Concepts
01:15:30 | Caching
01:22:37 | st.rerun()
01:24:55 | Fragments
01:28:22 | Multi-Pages App
01:32:27 | More Advanced Pages
'''

st.text(text)



python_code = """
def greet(name):
    return f"Hello, {name}!"
"""
st.code(python_code, language='python')

st.divider()

st.image('images/text.svg', use_container_width=True)

svg_url = 'https://www.svgrepo.com/show/283569/pie-chart.svg'
st.image(svg_url, use_container_width=True)


youtube_url = 'https://www.youtube.com/watch?v=iYYRH4apXDo'
st.video(youtube_url)

'lol'

df = pd.read_parquet('1INCHUSDT.parquet')
# keep only the first 5 columns
df = df.iloc[:, :6]
st.dataframe(df.head(1000))
st.table(df.head(10))
st.json(df.head(2).to_dict(orient='records'))
st.data_editor(df.head(10))
st.line_chart(df.head(100).set_index('t')['c'])

f'length of df: {len(df)}'

df = pd.read_parquet('3528_daily_ads.parquet')
df = df[['coordinates.latitude', 'coordinates.longitude']]
df.columns = ['lat', 'lon']
df = df.dropna(subset=['lat', 'lon'])
df = df.head(1000)
st.subheader('Map')
st.map(df)
st.subheader('Raw Data')


zoom = 101
radius = int(100 * (12 / zoom))  # scale radius with zoom

layer = pdk.Layer(
    "ScatterplotLayer",
    data=df,
    get_position='[lon, lat]',
    get_radius=10,
    get_fill_color=[255, 0, 0, 160],
)

view_state = pdk.ViewState(
    latitude=df['lat'].mean(),
    longitude=df['lon'].mean(),
    zoom=zoom,
)

st.pydeck_chart(pdk.Deck(layers=[layer], initial_view_state=view_state))