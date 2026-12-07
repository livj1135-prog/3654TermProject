import dash
from dash import html, dcc
from dash.dependencies import Input, Output, State
import dash_bootstrap_components as dbc
from backend import player_statistics, overview, transfer_statistics, market_statistics # Using Sid's Backend.py code - added by Sid

df = "https://github.com/dcaribou/transfermarkt-datasets"

app = dash.Dash(
    __name__,
    external_stylesheets=[
        dbc.themes.BOOTSTRAP,
        "https://fonts.googleapis.com/css2?family=Oxanium:wght@400;600;700&display=swap"
    ]
)

# Component callback when switching tabs so it doesn't reset
app.config.suppress_callback_exceptions = True # added by Sid 

app.layout = dbc.Container([
    html.H1(
        "World Soccer Statistics and Transfer Analytics",
        style={
            "textAlign": "center",
            "color": "white",
            "padding": "25px",
            "fontFamily": "Oxanium"
        }
    ),

    dcc.Tabs(
        id="tabs",
        value="overview",
        children=[
            dcc.Tab(
                label="Overview",
                value="overview",
                style={
                    "backgroundColor": "lightgrey",
                    "color": "#123456",
                    "fontFamily": "Oxanium"
                },
                selected_style={
                    "backgroundColor": "white",
                    "color": "#123456",
                    "fontWeight": "bold",
                    "fontFamily": "Oxanium"
                }
            ),

            dcc.Tab(
                label="Player Statistics",
                value="players",
                style={
                    "backgroundColor": "lightgrey",
                    "color": "#123456",
                    "fontFamily": "Oxanium"
                },
                selected_style={
                    "backgroundColor": "white",
                    "color": "#123456",
                    "fontWeight": "bold",
                    "fontFamily": "Oxanium"
                }
            ),

            dcc.Tab(
                label="Transfers",
                value="transfers",
                style={
                    "backgroundColor": "lightgrey",
                    "color": "#123456",
                    "fontFamily": "Oxanium"
                },
                selected_style={
                    "backgroundColor": "white",
                    "color": "#123456",
                    "fontWeight": "bold",
                    "fontFamily": "Oxanium"
                }
            ),

            dcc.Tab(
                label="Historical Markets",
                value="markets",
                style={
                    "backgroundColor": "lightgrey",
                    "color": "#123456",
                    "fontFamily": "Oxanium"
                },
                selected_style={
                    "backgroundColor": "white",
                    "color": "#123456",
                    "fontWeight": "bold",
                    "fontFamily": "Oxanium"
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
    Input("tabs", "value")
)
def display_tab(tab):

    if tab == "overview":
        return overview() # added overview tab display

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

if __name__ == "__main__":
    app.run(debug=True)
