# Modules
import plotly.graph_objects as go
import streamlit as st
import pandas as pd

# Files from project
from graph import find_graph_dots

st.set_page_config(page_title="Main page", layout="wide")
st.title("Интерактивный график точек")

inputs_col, graph_col = st.columns([1, 2], gap="large")

# Left column for user input (graph settings)
with inputs_col:
    coordinate_range = st.slider("Select a range for your coordinate system",
                                    -50,
                                    50,
                                    (-10, 10))

    expression = st.text_input(
        "Your graphic",
        placeholder="For example: y = x**2",
        max_chars=100
    )

# Right column for viewing graph
with graph_col:
    fig = go.Figure()

    fig.update_layout(
        height=500,
        margin=dict(l=40, r=20, t=20, b=40),
        showlegend=False,
        dragmode="pan",
    )

    # Ox settings
    fig.update_xaxes(
        title_text="x",
        range=list(coordinate_range),
        showgrid=True,
        zeroline=True,
        zerolinewidth=2,
        zerolinecolor="#888888",
        constrain="domain",
        fixedrange=True,
        dtick=5,
        minor=dict(
            dtick=1,
            showgrid=True,
            gridcolor='#1a1a1a'
        )
    )

    # Oy settings
    fig.update_yaxes(
        title_text="y",
        range=list(coordinate_range),
        showgrid=True,
        zeroline=True,
        zerolinewidth=2,
        zerolinecolor="#888888",
        scaleanchor="x",
        scaleratio=1,
        constrain="domain",
        fixedrange=True,
        dtick=5,
        minor=dict(
            dtick=1,
            showgrid=True,
            gridcolor='#1a1a1a'
        )
    )

    st.write("Your graph: " + expression)
    # Creating a graph
    if expression != "" and expression is not None and "=" in expression:
        values_x, values_y = find_graph_dots(expression, coordinate_range)
        fig.add_trace(
            go.Scatter(
                x=values_x,
                y=values_y,
                mode="markers",
                name="Выбранные точки",
                marker=dict(color="orange", size=2),
            )
        )

    # Chart settings
    st.plotly_chart(
        fig,
        width="stretch",
        config={"scrollZoom": True},
    )
