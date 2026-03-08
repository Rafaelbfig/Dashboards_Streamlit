import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Page configuration
st.set_page_config(
    page_title="Dashboards sobre Vinhos",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Data loading 
@st.cache_data
def load_data():
    # Dataset Loading
    df = pd.read_csv("WineQT.csv")
    
    # Rename the fields
    colunas_pt = {
        'fixed acidity': 'Acidez Fixa',
        'volatile acidity': 'Acidez Volátil',
        'citric acid': 'Ácido Cítrico',
        'residual sugar': 'Açúcar Residual',
        'chlorides': 'Cloretos',
        'free sulfur dioxide': 'Dióxido de Enxofre Livre',
        'total sulfur dioxide': 'Dióxido de Enxofre Total',
        'density': 'Densidade',
        'pH': 'pH',
        'sulphates': 'Sulfatos',
        'alcohol': 'Álcool',
        'quality': 'Qualidade'
    }
    return df.rename(columns=colunas_pt)

df = load_data()

# 2. SIDEBAR 
with st.sidebar:
    
    st.image("https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2942368%2F90b996c6c65b1bea73960fa7b71e8501%2F1.jpg?generation=1668514878206697&alt=media", use_container_width=True)
    st.title(" Qualidade dos Vinhos")
    st.markdown("---")
    
    # Widget 1: Slider 
    min_alc, max_alc = float(df['Álcool'].min()), float(df['Álcool'].max())
    filtro_alcool = st.slider(
        "Selecione o teor alcoólico:",
        min_alc, max_alc, (min_alc, max_alc)
    )
    
    # Widget 2: Selectbox 
    notas_disponiveis = sorted(df['Qualidade'].unique())
    filtro_qualidade = st.multiselect(
        "Notas de Qualidade:",
        options=notas_disponiveis,
        default=notas_disponiveis
    )

# Filter
df_filtrado = df[
    (df['Álcool'].between(filtro_alcool[0], filtro_alcool[1])) &
    (df['Qualidade'].isin(filtro_qualidade))
]

# Header
st.header("Análise exploratória sobre Vinhos")

# Columns
c1, c2, c3 = st.columns(3)
c1.metric("Amostras Selecionadas", len(df_filtrado))
c2.metric("Média de Álcool", f"{df_filtrado['Álcool'].mean():.2f}%")
c3.metric("pH Médio", f"{df_filtrado['pH'].mean():.2f}")

st.markdown("---")

# FIRST LINE OF GRAPHS  
col_graf1, col_graf2 = st.columns(2)

with col_graf1:
    # Graph 1: Box Plot
    st.subheader("Relação Álcool x Qualidade")
    fig1 = px.box(
        df_filtrado, 
        x="Qualidade", 
        y="Álcool", 
        color="Qualidade",
        title="Distribuição de Álcool por Nota de Qualidade",
        template="plotly_dark"
    )
    st.plotly_chart(fig1, use_container_width=True)

with col_graf2:
    # Graph 2: Scatter Plot
    st.subheader("Acidez Volátil vs pH")
    fig2 = px.scatter(
        df_filtrado, 
        x="Acidez Volátil", 
        y="pH", 
        color="Qualidade",
        size="Álcool",
        title="Impacto da Acidez no pH (Tamanho = Álcool)",
        template="plotly_dark"
    )
    st.plotly_chart(fig2, use_container_width=True)

# Second Line of graphs
col_graf3, col_graf4 = st.columns(2)

with col_graf3:
    # Graph 3: Bar chart (quantity per note)
    st.subheader("Contagem por Qualidade")
    # Grouping data for the Bar chart
    df_counts = df_filtrado['Qualidade'].value_counts().reset_index()
    df_counts.columns = ['Qualidade', 'Quantidade']
    
    fig3 = px.bar(
        df_counts,
        x="Qualidade",
        y="Quantidade",
        color="Qualidade",
        text_auto=True,
        title="Total de Amostras por Nota",
        template="plotly_dark",
        color_discrete_sequence=px.colors.sequential.Reds_r 
    )
    st.plotly_chart(fig3, use_container_width=True)

with col_graf4:
    # Graph 4: Heatmap (pH vs Açúcar)
    st.subheader("Densidade: pH vs Açúcar")
    fig4 = px.density_heatmap(
        df_filtrado,
        x="pH",
        y="Açúcar Residual",
        title="Concentração de pH e Açúcar Residual",
        template="plotly_dark",
        color_continuous_scale="Viridis"
    )
    st.plotly_chart(fig4, use_container_width=True)

# Display of the database below
st.markdown("---")
with st.expander("Ver base de dados completa "):
    st.dataframe(df_filtrado, use_container_width=True)