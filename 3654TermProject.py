import dash
from dash import html, dcc
from dash.dependencies import Input, Output, State
import dash_bootstrap_components as dbc
from backend import player_statistics, overview, transfer_statistics, market_statistics, leagueTransfers, \
    player_evaluations  # Using Sid's Backend.py code - added by Sid

df = "https://github.com/dcaribou/transfermarkt-datasets"

app = dash.Dash(
    __name__,
    external_stylesheets=[
        dbc.themes.BOOTSTRAP,
        "https://fonts.googleapis.com/css2?family=Oxanium:wght@400;600;700&display=swap"
    ]
)
server = app.server

# Component callback when switching tabs so it doesn't reset
app.config.suppress_callback_exceptions = True  # added by Sid

app.layout = dbc.Container([
    html.H1(
        "World Soccer Statistics and Transfer Analytics",
        style={
            "textAlign": "center",
            "color": "white",
            "padding": "25px",
            "fontSize": "50px",
            "fontFamily": "Oxanium"
        }
    ),

    dbc.Tabs(
        id="tabs",
        active_tab="overview",
        class_name="justify-content-center",
        children=[
            dbc.Tab(
                label="Overview",
                tab_id="overview",
                style={
                    "backgroundColor": "lightgrey",
                    "color": "#123456",
                    "fontFamily": "Oxanium",
                    "fontSize": "20px"

                },
                active_tab_style={
                    "backgroundColor": "white",
                    "color": "#123456",
                    "fontWeight": "bold",
                    "fontFamily": "Oxanium",
                    "fontSize": "20px"
                }
            ),

            dbc.Tab(
                label="Player Statistics",
                tab_id="players",
                style={
                    "backgroundColor": "lightgrey",
                    "color": "#123456",
                    "fontFamily": "Oxanium",
                    "fontSize": "20px"
                },
                active_tab_style={
                    "backgroundColor": "white",
                    "color": "#123456",
                    "fontWeight": "bold",
                    "fontFamily": "Oxanium",
                    "fontSize": "20px"
                }
            ),

            dbc.Tab(
                label="Transfers",
                tab_id="transfers",
                style={
                    "backgroundColor": "lightgrey",
                    "color": "#123456",
                    "fontFamily": "Oxanium",
                    "fontSize": "20px"
                },
                active_tab_style={
                    "backgroundColor": "white",
                    "color": "#123456",
                    "fontWeight": "bold",
                    "fontFamily": "Oxanium",
                    "fontSize": "20px"
                }
            ),

            dbc.Tab(
                label="Historical Markets",
                tab_id="markets",
                style={
                    "backgroundColor": "lightgrey",
                    "color": "#123456",
                    "fontFamily": "Oxanium",
                    "fontSize": "20px"
                },
                active_tab_style={
                    "backgroundColor": "white",
                    "color": "#123456",
                    "fontWeight": "bold",
                    "fontFamily": "Oxanium",
                    "fontSize": "20px"
                }
            ),
            dbc.Tab(
                label="Player Evaluations",
                tab_id="evaluations",
                style={
                    "backgroundColor": "lightgrey",
                    "color": "#123456",
                    "fontFamily": "Oxanium",
                    "fontSize": "20px"
                },
                active_tab_style={
                    "backgroundColor": "white",
                    "color": "#123456",
                    "fontWeight": "bold",
                    "fontFamily": "Oxanium",
                    "fontSize": "20px"
                }
            ),
            dbc.Tab(
                label="Statistical Analysis",
                tab_id="analysis",
                style={
                    "backgroundColor": "lightgrey",
                    "color": "#123456",
                    "fontFamily": "Oxanium",
                    "fontSize": "20px"
                },
                active_tab_style={
                    "backgroundColor": "white",
                    "color": "#123456",
                    "fontWeight": "bold",
                    "fontFamily": "Oxanium",
                    "fontSize": "20px"
                }
            )
        ]
    ),

    html.Div(
        id="tab-content",
        style={
            "padding": "20px",
            "color": "white",
            "fontFamily": "Oxanium"
        }
    )

], fluid=True, style={
    "backgroundColor": "#123456",
    "minHeight": "100vh",
    "padding": "0px",
    "fontFamily": "Oxanium"
})


@app.callback(
    Output("tab-content", "children"),
    Input("tabs", "active_tab")
)
def display_tab(tab):
    if tab == "overview":
        return overview()  # added overview tab display

    elif tab == "analysis":
        return html.Div([
            html.H2("Statistical Analysis"),

            dbc.Row([
                dbc.Col([
                    html.H4("Correlation Analysis"),
                    html.Img(src=app.get_asset_url("correlation.png"), style={"width": "100%"})
                ], width=6),

                dbc.Col([
                    html.H4("Principal Component Analysis"),
                    html.Img(src=app.get_asset_url("pca.png"), style={"width": "100%"})
                ], width=6)
            ]),

            html.Hr(),

            dbc.Row([
                dbc.Col([
                    html.H4("K-means Clustering"),
                    html.Img(src=app.get_asset_url("clustering.png"), style={"width": "100%"})
                ], width=6),

                dbc.Col([
                    html.H4("LDA Classification"),
                    html.Img(src=app.get_asset_url("lda.png"), style={"width": "100%"})
                ], width=6)
            ]),

            html.Hr(),

            dbc.Row([
                dbc.Col([
                    html.H4("Linear Regression"),
                    html.Img(src=app.get_asset_url("regression.png"), style={"width": "100%"})
                ], width=6),

                dbc.Col([
                    html.H4("Singular Value Decomposition"),
                    html.Img(src=app.get_asset_url("svd.png"), style={"width": "100%"})
                ], width=6)
            ]),

            html.Hr(),

            dbc.Row([
                dbc.Col([
                    html.H4("Outlier Detection and Removal"),
                    html.Img(src=app.get_asset_url("outliers.png"), style={"width": "100%"})
                ], width=6),

                dbc.Col([
                    html.H4("Hypothesis Testing"),
                    html.Img(src=app.get_asset_url("hypothesis.png"), style={"width": "100%"})
                ], width=6)
            ])

        ], style={"textAlign": "center"})
    elif tab == "evaluations":
        return html.Div([
            html.H2("Player Evaluations"),
            html.H5("Select Performance Statistic"),

            dbc.Select(
                id="evaluation-stat",
                options=[
                    {"label": "Goals", "value": "goals"},
                    {"label": "Assists", "value": "assists"},
                    {"label": "Minutes Played", "value": "minutes_played"}
                ],
                value="goals",
            ),

            dcc.Slider(
                id="evaluation-slider",
                min=10,
                max=10000,
                step=10,
                value=100,
                marks={i: {"label": str(i), "style": {"color": "white"}} for i in range(10, 10000, 1000)}
            ),

            html.Div(
                id="evaluation-content",
                style={"padding": "20px"}
            )
        ])

    elif tab == "players":
        return html.Div([
            dcc.Tabs(
                id="player-tabs",
                value="league",
                children=[
                    dcc.Tab(
                        label="League View",
                        value="league",
                        style={
                            "backgroundColor": "lightgrey",
                            "color": "#123456",
                            "fontFamily": "Oxanium",
                            "padding": "10px"
                        },
                        selected_style={
                            "backgroundColor": "white",
                            "color": "#123456",
                            "fontWeight": "bold",
                            "fontFamily": "Oxanium",
                            "padding": "10px"
                        }
                    ),

                    dcc.Tab(
                        label="Team View",
                        value="team",
                        style={
                            "backgroundColor": "lightgrey",
                            "color": "#123456",
                            "fontFamily": "Oxanium",
                            "padding": "10px"
                        },
                        selected_style={
                            "backgroundColor": "white",
                            "color": "#123456",
                            "fontWeight": "bold",
                            "fontFamily": "Oxanium",
                            "padding": "10px"
                        }
                    )
                ]
            ),

            html.Div(
                id="player-content",
                style={"padding": "20px"}
            )
        ])

    elif tab == "transfers":
        return html.Div([
            dcc.Tabs(
                id="transfer-tabs",
                value="league",
                children=[
                    dcc.Tab(
                        label="League View",
                        value="league",
                        style={
                            "backgroundColor": "lightgrey",
                            "color": "#123456",
                            "fontFamily": "Oxanium",
                            "padding": "10px"
                        },
                        selected_style={
                            "backgroundColor": "white",
                            "color": "#123456",
                            "fontWeight": "bold",
                            "fontFamily": "Oxanium",
                            "padding": "10px"
                        }
                    ),

                    dcc.Tab(
                        label="Team View",
                        value="team",
                        style={
                            "backgroundColor": "lightgrey",
                            "color": "#123456",
                            "fontFamily": "Oxanium",
                            "padding": "10px"
                        },
                        selected_style={
                            "backgroundColor": "white",
                            "color": "#123456",
                            "fontWeight": "bold",
                            "fontFamily": "Oxanium",
                            "padding": "10px"
                        }
                    )
                ]
            ),

            html.Div(
                id="transfer-content",
                style={"padding": "20px"}
            )
        ])

    elif tab == "markets":
        return html.Div([
            dcc.Tabs(
                id="market-tabs",
                value="league",
                children=[
                    dcc.Tab(
                        label="League View",
                        value="league",
                        style={
                            "backgroundColor": "lightgrey",
                            "color": "#123456",
                            "fontFamily": "Oxanium",
                            "padding": "10px"
                        },
                        selected_style={
                            "backgroundColor": "white",
                            "color": "#123456",
                            "fontWeight": "bold",
                            "fontFamily": "Oxanium",
                            "padding": "10px"
                        }
                    ),

                    dcc.Tab(
                        label="Team View",
                        value="team",
                        style={
                            "backgroundColor": "lightgrey",
                            "color": "#123456",
                            "fontFamily": "Oxanium",
                            "padding": "10px"
                        },
                        selected_style={
                            "backgroundColor": "white",
                            "color": "#123456",
                            "fontWeight": "bold",
                            "fontFamily": "Oxanium",
                            "padding": "10px"
                        }
                    )
                ]
            ),

            html.Div(
                id="market-content",
                style={"padding": "20px"}
            )
        ])


@app.callback(
    Output("player-content", "children"),
    Input("player-tabs", "value")
)
def display_player_tab(tab):
    return player_statistics(tab)


# Transfer Statistics callback - added by Sid
@app.callback(
    Output("transfer-content", "children"),
    Input("transfer-tabs", "value")
)
def display_transfer_tab(tab):
    return transfer_statistics(tab)


# Historical Markets callback
@app.callback(
    Output("market-content", "children"),
    Input("market-tabs", "value")
)
def display_market_tab(tab):
    return market_statistics(tab)


# League spending callback
@app.callback(
    Output("selected-league-spending", "children"),
    Input("league_select", "value")
)
def update_league_spending(league):
    if league is None:
        return "Select a league to see its spending"
    data = leagueTransfers[leagueTransfers["domestic_competition_id"] == league
                           ]
    if data.empty:
        return "No data"
    fee = data.iloc[0]["transfer_fee"]

    return f"{league}: €{fee:,.0f}"


# Player Evaluations callback
@app.callback(
    Output("evaluation-content", "children"),
    Input("evaluation-stat", "value"),
    Input("evaluation-slider", "value"))
def display_evaluations(stat, top_x):
    return player_evaluations(stat, top_x)


if __name__ == "__main__":
    app.run(debug=True)
