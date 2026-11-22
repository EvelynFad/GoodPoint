# Modules
import plotly.graph_objects as go
import streamlit as st
import pandas as pd

# Files from project
from graph import find_graph_dots, find_good_dots

st.set_page_config(page_title="Main page", layout="wide")
st.title("Интерактивный график точек")

inputs_col, graph_col = st.columns([1, 1.5])

# Left column for user input (graph settings)
with inputs_col:
    coordinate_range = st.slider(
        "Select a range for your coordinate system",
        -50,
        50,
        (-10, 10)
    )

    expression = st.text_input(
        "Your graphic",
        placeholder="For example: y = x**2",
        max_chars=100
    )

    if expression != "" and expression is not None and "=" in expression:
        lvl_1, lvl_2, lvl_3 = find_good_dots(expression, coordinate_range)

        # Lvl 1
        good_values_x_1 = []
        good_values_y_1 = []
        for pair in lvl_1:
            good_values_x_1.append(pair[0])
            good_values_y_1.append(pair[1])
        table_good_coords_1 = pd.DataFrame({
            "x": good_values_x_1,
            "y": good_values_y_1
        })

        # Lvl 2
        good_values_x_2 = []
        good_values_y_2 = []
        for pair in lvl_2:
            good_values_x_2.append(pair[0])
            good_values_y_2.append(pair[1])
        table_good_coords_2 = pd.DataFrame({
            "x": good_values_x_2,
            "y": good_values_y_2
        })

        # Lvl 3
        good_values_x_3 = []
        good_values_y_3 = []
        for pair in lvl_3:
            good_values_x_3.append(pair[0])
            good_values_y_3.append(pair[1])
        table_good_coords_3 = pd.DataFrame({
            "x": good_values_x_3,
            "y": good_values_y_3
        })

        dots_1_col, dots_2_col, dots_3_col = st.columns(3)
        with dots_1_col:
            st.table(table_good_coords_1, hide_index=True)
        with dots_2_col:
            st.table(table_good_coords_2, hide_index=True)
        with dots_3_col:
            st.table(table_good_coords_3, hide_index=True)

# Right column for coordinate system
with graph_col:
    fig = go.Figure()

    fig.update_layout(
        autosize=True,
        height=800,
        #margin=dict(l=40, r=20, t=20, b=40),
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

    # Creating a graph
    if expression != "" and expression is not None and "=" in expression:
        try:
            values_x, values_y = find_graph_dots(expression, coordinate_range)
            fig.add_trace(
                go.Scatter(
                    x=values_x,
                    y=values_y,
                    mode="lines+markers",
                    name="Выбранные точки",
                    marker=dict(color="orange", size=2),
                )
            )
        except Exception as err:
            st.error(f"Не удалось построить график: {err}")

    # Chart settings
    st.plotly_chart(
        fig,
        width="stretch",
        config={"scrollZoom": True},
    )
