
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title='DashVacina', layout='wide')

df=pd.read_csv('/content/vacinacao_corrigido.csv')

st.title('Um DASHVACINA: um Dashboard sobre dados de Vacinação')

df['date']=pd.to_datetime(df['date'])

df['location']=df['location'].str.strip()
df['location']=df['location'].str.upper()
df['location']=df['location'].str.replace('BRAZIL', 'BRASIL')

fig1 = px.line(df,
               x = 'date',
               y = 'total_vaccinations',
               color = 'location',
               title = 'Total de Vacinações por Data e Países')
fig1.show()

df_filtro=df.query('location == "BRASIL" or location == "INDIA" or location == "UNITED STATES"')
fig2 = px.pie(df_filtro, values= 'people_fully_vaccinated',
               names = 'location', title = 'Total de Vacinações por Data e Países')
fig2.show()

st.ploty.chart(fig1, use_container_width=True)
st.ploty.chart(fig2, use_container_width=True)
