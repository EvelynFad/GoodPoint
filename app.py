# Modules
import plotly.graph_objects as go
import streamlit as st
import pandas as pd

# Files from project
from graph import find_graph_dots, find_good_dots


# Pairs x and y to pd.DataFrame
def _pairs_to_df(pairs: list) -> pd.DataFrame:
    return pd.DataFrame({
        "x": [pair[0] for pair in pairs],
        "y": [pair[1] for pair in pairs],
    })


st.set_page_config(page_title="Main page", layout="wide")
st.title("Good point finder")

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
        try:
            lvl_1, lvl_2, lvl_3 = find_good_dots(expression, coordinate_range)

            table_good_coords_1 = _pairs_to_df(lvl_1)
            table_good_coords_2 = _pairs_to_df(lvl_2)
            table_good_coords_3 = _pairs_to_df(lvl_3)

            dots_1_col, dots_2_col, dots_3_col = st.columns(3)
            with dots_1_col:
                st.table(table_good_coords_1, hide_index=True)
            with dots_2_col:
                st.table(table_good_coords_2, hide_index=True)
            with dots_3_col:
                st.table(table_good_coords_3, hide_index=True)
        except Exception as err:
            st.error(f"{err}")

# Right column for coordinate system
with graph_col:
    fig = go.Figure()

    fig.update_layout(
        autosize=True,
        height=800,
        showlegend=True,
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
                    mode="lines",
                    name="Graph",
                    marker=dict(color="orange", size=2),
                )
            )
        except Exception as err:
            st.error(f"{err}")

        try:
            # Settings for dots
            good_levels = [
                ("Lvl 1 (integers)", lvl_1, "#00e676", 8),
                ("Lvl 2 (1/2)", lvl_2, "#29b6f6", 7),
                ("Lvl 3 (1/3, 1/4)", lvl_3, "#ffeb3b", 6),
            ]

            # Drawing these dots
            for label, points, color, marker_size in good_levels:
                # If there are any points in lists
                if points:
                    fig.add_trace(
                        go.Scatter(
                            x=[p[0] for p in points],
                            y=[p[1] for p in points],
                            mode="markers",
                            name=label,
                            marker=dict(
                                color=color,
                                size=marker_size,
                                line=dict(width=1, color="black"),
                            ),
                        )
                    )
        except Exception as err:
            st.error(f"{err}")

    # Chart settings
    st.plotly_chart(
        fig,
        width="stretch",
        config={"scrollZoom": True},
    )