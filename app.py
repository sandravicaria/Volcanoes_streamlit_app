import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from urllib.request import urlopen
import json
from copy import deepcopy


# '''
# This is my long comment
# over multiple lines
# '''
@st.cache_data
def load_data(path):
    df = pd.read_csv(path, index_col=0)
    return df

volc_raw = load_data(path = "volcano_ds_pop.csv")
volcano_df = deepcopy(volc_raw)

st.title("Streamlit Mini Project")
st.header("Volcanoes of the World")

if st.checkbox("Show Dataframe"):
    st.subheader("This is my dataset:")
    st.dataframe(data=volcano_df)

left_col, middle_col,right_col, final_col = st.columns([1,1,1,1])

types = ["All"] + sorted(pd.unique(volcano_df["Type"]))
type = left_col.selectbox("Choose a Volcano Type", types)

if type == "All":
    reduced_df = volcano_df
else:
    reduced_df = volcano_df[volcano_df["Type"] == type]

status = ["All"] + sorted(pd.unique(reduced_df["Status"]))
stat = middle_col.selectbox("Choose Volcano Status", status)

if stat != "All":
    reduced_df = reduced_df[reduced_df["Status"] == stat]

hemispheres = ["Northern Hemisphere", "Southern Hemisphere"]
hemisphere = final_col.radio("Choose Hemisphere", hemispheres)
if hemisphere == 'Northern Hemisphere':
    reduced_df = reduced_df[reduced_df['Latitude'] >= 0]
else:
    reduced_df = reduced_df[reduced_df['Latitude'] < 0]
    
countries = ["All"] + sorted(pd.unique(reduced_df["Country"]))
country = right_col.selectbox("Choose Country", countries)
if country != "All":
    reduced_df = reduced_df[reduced_df["Country"] == country]





reduced_df['Size'] = reduced_df['Elev'].abs() * 0.000002
fig = px.scatter_map(reduced_df,
                        lat='Latitude',
                        lon='Longitude',
                        color='Type',
                        size = 'Size',
                        hover_name='Volcano Name',
                            hover_data={
                                'Type': True,
                                'Country': True,
                                'Region': False,
                                'Status': True,
                                'Elev': True,
                                'Size': False,  
                                'Latitude': False,     
                                'Longitude': False,
                                'Last Known': False
                             },
                        zoom=1.5,
                        title="<b>Volcanoes of the World</b>",
                        color_discrete_sequence=px.colors.qualitative.Plotly)

fig.update_layout(
                    title={"font_size":20,
                         "xanchor":"center", "x":0.38,
                        "yanchor":"bottom", "y":0.95},
                    title_font=dict(size=24, color='Black', family='Arial, sans-serif'),
                    height=800,
                    width=1300,
                    #autosize=False,
                    hovermode='closest',
                    map=dict(
                        style='open-street-map'
                    ),
                    legend_title_text='Volcano Type',
                    showlegend = False
)

st.plotly_chart(fig)

st.subheader("Number of Volcanoes per Country")

volcano_counts = (
    reduced_df["Country"]
    .value_counts()
    .reset_index()
)

st.dataframe(volcano_counts.head())

country_counts = reduced_df['Country'].value_counts().reset_index()
country_counts.columns = ['Country', 'Count']

count_fig = px.choropleth(
    country_counts,
    locations='Country',
    locationmode='country names',
    color='Count',
    hover_name='Country',
    hover_data={'Count': True},
    color_continuous_scale='dense',
    title='Number of Volcanoes per Country'
)
count_fig.update_layout(
    geo=dict(
        showframe=False,           
        showcoastlines=True,       
        coastlinecolor='gray',
        showlakes=False,            
        lakecolor='lightblue',
        landcolor='lightgray',
        showcountries=True,
        countrycolor='darkgray',
        projection_type='natural earth',
        center=dict(lat=10, lon=0)
    ),
    margin={"r":0,"t":50,"l":0,"b":0},
    title_font=dict(size=24, color='Black', family='Arial, sans-serif'),
    height=700,
    width=1200
)

st.plotly_chart(count_fig)
