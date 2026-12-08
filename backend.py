import pandas as pd
import plotly.express as px
from dash import html, dcc
from dash.dependencies import Input, Output
import dash_bootstrap_components as dbc

# Loading the datasets
appearances = pd.read_csv("data/appearances.csv")
clubs = pd.read_csv("data/clubs.csv")
valuations = pd.read_csv("data/player_valuations.csv")
players = pd.read_csv("data/players.csv")
transfers = pd.read_csv("data/transfers.csv")

# Adding club names to appearances
appearances = appearances.merge(
    clubs[["club_id", "name"]],
    left_on="player_club_id",
    right_on="club_id",
    how="left"
)
appearances = appearances.rename(columns={"name": "team"})

# Adding league information to transfers
transfers = transfers.merge(
    clubs[["club_id", "domestic_competition_id"]],
    left_on="to_club_id",
    right_on="club_id",
    how="left"
)

# Adding player names to market valuations
valuations = valuations.merge(
    players[["player_id", "name"]],
    on="player_id",
    how="left"
)

# Extracting the year from valuation dates
valuations["year"] = pd.to_datetime(valuations["date"]).dt.year

########################################################################################################################
# Calculating player statistics by league & team
leagueStats = appearances.groupby(["competition_id", "player_id", "player_name"])[["goals", "assists", "minutes_played"]].sum()
leagueStats = leagueStats.reset_index()
teamStats = appearances.groupby(["team", "player_id", "player_name"])[["goals", "assists", "minutes_played"]].sum()
teamStats = teamStats.reset_index()

# Calculating transfer spending by league & team
leagueTransfers = transfers.groupby("domestic_competition_id")["transfer_fee"].sum(min_count=1).reset_index()
teamTransfers = transfers.groupby("to_club_name")["transfer_fee"].sum(min_count=1).reset_index()

# Calculating historical market values by league & team
leagueMarkets = valuations.groupby(["year", "player_club_domestic_competition_id"])["market_value_in_eur"].mean().reset_index()
teamMarkets = valuations.groupby(["year", "current_club_name"])["market_value_in_eur"].mean().reset_index()

# Calculating total statistics for all players
playerValues = appearances.groupby("player_id")[["goals", "assists", "minutes_played"]].sum(min_count=1).reset_index()

# Adding player names, market values, club info, league info.
playerValues = playerValues.merge(players[["player_id", "name", "market_value_in_eur","current_club_id"]],on="player_id")
playerValues = playerValues.merge(clubs[["club_id", "name", "domestic_competition_id"]],left_on="current_club_id",right_on="club_id")

# Changing axes titles and getting rid of NA values
playerValues = playerValues.rename(columns={"name_x": "player","name_y": "club"})
playerValues = playerValues.dropna(subset=["market_value_in_eur"])

# Selecting the top 10 leagues and getting their market data
topLeagues = valuations["player_club_domestic_competition_id"].value_counts().head(10).index
topTeams = valuations["current_club_name"].value_counts().head(10).index
leagueMarkets = leagueMarkets[leagueMarkets["player_club_domestic_competition_id"].isin(topLeagues)]
teamMarkets = teamMarkets[teamMarkets["current_club_name"].isin(topTeams)]

########################################################################################################################
# Sorting player statistics by goals
leagueStats = leagueStats.sort_values("goals", ascending=False)
teamStats = teamStats.sort_values("goals", ascending=False)

# Sorting transfer spending
leagueTransfers = leagueTransfers.sort_values("transfer_fee", ascending=False)
teamTransfers = teamTransfers.sort_values("transfer_fee", ascending=False)

########################################################################################################################
# Testing player statistics
print(leagueStats.head(10))
print(teamStats.head(10))

########################################################################################################################
# Creating functions for everything

# Displaying player statistics
def player_statistics(tab):
    if tab == "league":
        data = leagueStats
    elif tab == "team":
        data = teamStats
    return dbc.Table.from_dataframe(
        data.head(100),
        striped=True,
        bordered=True,
        hover=True,
        color="dark"
    )

# Displaying stuff on the overview tab
def overview():
    # Converting league IDs to actual names - taken from GitHub where data was from
    leagueNames = {
        "GB1": "Premier League",
        "IT1": "Serie A",
        "ES1": "La Liga",
        "L1": "Bundesliga",
        "FR1": "Ligue 1",
        "SA1": "Saudi Pro League",
        "PO1": "Liga Portugal",
        "BRA1": "Brasileirão Série A",
        "RU1": "Russian Premier League",
        "TR1": "Süper Lig"
    }
    # Selecting the top 10 leagues & changing default name
    top10 = leagueTransfers.head(10).copy()
    league_options = [
        {"label" : league, "value" : league}
        for league in leagueTransfers["domestic_competition_id"].dropna().unique()
    ]
    top10["domestic_competition_id"] = top10["domestic_competition_id"].replace(leagueNames)

    return html.Div([
        html.H2("Dataset Overview"),
        dbc.Row([
            dbc.Col(
                dbc.Card([
                    dbc.CardHeader("Total Players"),
                    dbc.CardBody(html.H4(f"{len(players):,}"))
                    ]), width=4),
        dbc.Col(
            dbc.Card([
                dbc.CardHeader("Total Clubs"),
                dbc.CardBody(html.H4(f"{len(clubs):,}"))
            ]), width=4),
        dbc.Col(
            dbc.Card([
                dbc.CardHeader("Total Appearances"),
                dbc.CardBody(html.H4(f"{len(appearances):,}"))
            ]), width=4),
            ]),
     dbc.Row([
        dbc.Col(
            dbc.Card([
                dbc.CardHeader("Total Transfers"),
                dbc.CardBody(html.H4(f"{len(transfers):,}"))
            ]), width=4,),
        dbc.Col(
            dbc.Card([
                dbc.CardHeader("Total Market Valuations"),
                dbc.CardBody(html.H4(f"{len(valuations):,}"))
            ]), width=4,),
            ],justify="center"),
        dbc.Select(
            id="league_select",
            options=league_options,
            placeholder="Select League",
        ),
        html.Div(id="selected-league-spending"),
        html.Hr(),
        html.H2("Top 10 Highest-Spending Leagues"),
        html.Ol([html.Li(f"{row['domestic_competition_id']}: €{row['transfer_fee']:,.0f}")
                 for index, row in top10.iterrows()], style={
            "fontSize": "22px",
            "lineHeight": "2",
            "listStylePosition": "inside",
            "paddingLeft": "0"
        }),
    ], style={"textAlign": "center"})

# Displaying the transfer statistics in the tab
def transfer_statistics(tab):
    if tab == "league":
        data = leagueTransfers
    elif tab == "team":
        data = teamTransfers

    # Formatting transfer fees
    data = data.copy()
    data["transfer_fee"] = data["transfer_fee"].map("€{:,.0f}".format, na_action="ignore")

    return dbc.Table.from_dataframe(
        data.head(100),
        striped=True,
        bordered=True,
        hover=True,
        color="dark"
    )

# Displaying the historical market statistics on the tab
def market_statistics(tab):
    if tab == "league":
        data = leagueMarkets
        group = "player_club_domestic_competition_id"
    elif tab == "team":
        data = teamMarkets
        group = "current_club_name"
    fig = px.line(
        data,
        x="year",
        y="market_value_in_eur",
        color=group,
        title="Historical Market Values",
        labels={
            "year": "Year",
            "market_value_in_eur": "Average Market Value (€)"
        },
        template="plotly_dark"
    )
    return dcc.Graph(figure=fig)

# Displaying player evaluations
def player_evaluations(stat, top_x):
    # Selecting the top x players based on slider for goals, assists, and minutes played
    data = playerValues.sort_values(stat, ascending=False).head(top_x)
    fig = px.scatter(
        data,
        x=stat,
        y="market_value_in_eur",
        hover_name="player",
        hover_data=["club", "domestic_competition_id"],
        title=f"Top {top_x} Players: {stat.replace('_', ' ').title()} vs Market Value",
        labels={
            "goals": "Total Goals",
            "assists": "Total Assists",
            "minutes_played": "Total Minutes Played",
            "market_value_in_eur": "Market Value (€)"
        },
        opacity=0.7,
        template="plotly_dark"
    )
    return dcc.Graph(figure=fig)
