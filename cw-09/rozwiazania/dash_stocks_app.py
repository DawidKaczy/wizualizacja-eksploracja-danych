"""
Dash dashboard ze slajdów Cw 17/18 Plotly.
Uruchom:  python dash_stocks_app.py
Otwórz:   http://127.0.0.1:8050/
"""

from dash import Dash, html, dcc, Input, Output
import plotly.express as px
import plotly.graph_objects as go

app = Dash(__name__)
df = px.data.stocks()


def stock_prices(ticker="GOOG"):
    fig = go.Figure(
        [
            go.Scatter(
                x=df["date"],
                y=df[ticker],
                line=dict(color="firebrick", width=4),
                name=ticker,
            )
        ]
    )
    fig.update_layout(
        title="Prices over time",
        xaxis_title="Dates",
        yaxis_title="Prices",
        template="plotly_white",
    )
    return fig


app.layout = html.Div(
    id="parent",
    children=[
        html.H1(
            id="H1",
            children="Styling using html components",
            style={"textAlign": "center", "marginTop": 40, "marginBottom": 40},
        ),
        dcc.Dropdown(
            id="dropdown",
            options=[
                {"label": "Google", "value": "GOOG"},
                {"label": "Apple", "value": "AAPL"},
                {"label": "Amazon", "value": "AMZN"},
            ],
            value="GOOG",
        ),
        dcc.Graph(id="line_plot", figure=stock_prices()),
    ],
)


@app.callback(
    Output(component_id="line_plot", component_property="figure"),
    Input(component_id="dropdown", component_property="value"),
)
def graph_update(dropdown_value):
    print(dropdown_value)
    fig = go.Figure(
        [
            go.Scatter(
                x=df["date"],
                y=df[dropdown_value],
                line=dict(color="firebrick", width=4),
                name=dropdown_value,
            )
        ]
    )
    fig.update_layout(
        title=f"{dropdown_value} – stock prices over time",
        xaxis_title="Dates",
        yaxis_title="Prices",
        template="plotly_white",
    )
    return fig


if __name__ == "__main__":
    app.run(debug=True, port=8050)
