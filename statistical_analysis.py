import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, r2_score
from sklearn.linear_model import LinearRegression

from backend import appearances, players, valuations



# 2024 Player appearances
dates = pd.to_datetime(appearances["date"])
data = appearances[dates.dt.year == 2024]

# Player statistic calculations and filtering
columns = ["goals", "assists", "minutes_played", "yellow_cards", "red_cards"]
playerStats = data.groupby("player_id")[columns].sum(min_count=1).reset_index()
playerStats = playerStats[playerStats["minutes_played"] >= 900].copy()
playerStats = playerStats.merge(players[["player_id", "name", "position"]],on="player_id")

# Selecting market valuations from early 2025 & adding them
values = valuations.copy()
values["date"] = pd.to_datetime(values["date"])
values = values[(values["date"] >= "2025-01-01") &(values["date"] < "2025-04-01")]
values = values.sort_values("date").drop_duplicates("player_id")
playerStats = playerStats.merge(values[["player_id", "market_value_in_eur"]],on="player_id")

# Removing missing and invalid values
playerStats = playerStats.dropna(subset=columns + ["position", "market_value_in_eur"])
playerStats = playerStats[playerStats["market_value_in_eur"] > 0].copy()

# Finding different statics for every 90 minutes of a game
playerStats["goals90"] = playerStats["goals"] * 90 / playerStats["minutes_played"]
playerStats["assists90"] = playerStats["assists"] * 90 / playerStats["minutes_played"]
playerStats["yellow90"] = playerStats["yellow_cards"] * 90 / playerStats["minutes_played"]
playerStats["red90"] = playerStats["red_cards"] * 90 / playerStats["minutes_played"]

# Transforming market value & selecting variables to analyze
playerStats["logValue"] = np.log10(playerStats["market_value_in_eur"])
features = ["goals90", "assists90", "yellow90","red90", "minutes_played"]
X = playerStats[features]
scaledData = StandardScaler().fit_transform(X)

########################################################################################################################
# Correlation Analysis nd Heatmap

correlation = playerStats[features + ["logValue"]].corr()
# Renaming variables for the graph
labels = {
    "goals90": "Goals per 90",
    "assists90": "Assists per 90",
    "yellow90": "Yellow Cards per 90",
    "red90": "Red Cards per 90",
    "minutes_played": "Minutes Played",
    "logValue": "Log Market Value"
}
correlation = correlation.rename(index=labels, columns=labels)

plt.figure(figsize=(10, 8))
sns.heatmap(
    correlation,
    annot=True,
    cmap="RdBu_r",
    fmt=".2f",
    vmin=-1,
    vmax=1,
    cbar_kws={"label": "Pearson Correlation"}
)

plt.title("Relationship Between Player Performance and Market Value")
plt.xticks(rotation=35, ha="right")
plt.yticks(rotation=0)
plt.tight_layout()
plt.savefig("assets/correlation.png")
plt.show()

########################################################################################################################
# PCA Analysis

pca = PCA()
pca.fit(scaledData)

variance = pca.explained_variance_ratio_ * 100
cumulative = np.cumsum(variance)
components = np.arange(1, len(variance) + 1)

plt.figure(figsize=(9, 6))
bars = plt.bar(components, variance, label="Individual Explained Variance")
plt.bar_label(bars, fmt="%.1f%%", padding=3)

plt.plot(
    components,
    cumulative,
    marker="o",
    color="red",
    label="Cumulative Explained Variance"
)

plt.xlabel("Principal Component")
plt.ylabel("Explained Variance (%)")

plt.title("PCA of Player Performance Statistics")
plt.xticks(components,["PC1", "PC2", "PC3", "PC4", "PC5"])
plt.ylim(0, 110)
plt.legend()
plt.tight_layout()
plt.savefig("assets/pca.png")
plt.show()

########################################################################################################################
# K-means clustering for goals and assists with 3 clusters

# SGetting offensive data and standardizing alongside clustering
clusterData = playerStats[["goals90", "assists90"]]
scaledClusters = StandardScaler().fit_transform(clusterData)

# Creating 3 clusters & plotting said clusters
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
playerStats["cluster"] = kmeans.fit_predict(scaledClusters)

# Naming the clusters & plotting them
clusterNames = {0: "Lower Offensive Output", 1: "Goal Scorers", 2: "Playmakers"}
playerStats["clusterName"] = playerStats["cluster"].map(clusterNames)

plt.figure(figsize=(9, 6))
sns.scatterplot(
    data=playerStats,
    x="goals90",
    y="assists90",
    hue="clusterName",
    hue_order=list(clusterNames.values()),
    palette="Set1",
    alpha=0.6
)

plt.xlabel("Goals per 90 Minutes")
plt.ylabel("Assists per 90 Minutes")
plt.title("Player Offensive Performance Profiles (K-means, K=3)")
plt.legend(title="Player Profiles")
plt.tight_layout()
plt.savefig("assets/clustering.png")
plt.show()


########################################################################################################################
# LDA Analysis

# Selecting variable and training a model
y = playerStats["position"]

Xtrain, Xtest, ytrain, ytest = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
lda = LinearDiscriminantAnalysis()
lda.fit(Xtrain, ytrain)

# Predicting positions, calculating accuracy, and making confusion matrix
predictions = lda.predict(Xtest)
accuracy = accuracy_score(ytest, predictions)
matrix = confusion_matrix(ytest, predictions, labels=lda.classes_)


# Plotting heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(
    matrix,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=lda.classes_,
    yticklabels=lda.classes_
)

plt.xlabel("Predicted Position")
plt.ylabel("Actual Position")
plt.title(f"LDA Position Classification ({accuracy:.2%})")
plt.tight_layout()
plt.savefig("assets/lda.png")
plt.show()

print("LDA Accuracy:", accuracy)

########################################################################################################################
# Linear Regression plot for goals and market value

# Selecting goals and market value
Xreg = playerStats[["goals90"]]
yreg = playerStats["logValue"]

# Splitting the data & training the model
Xtrain, Xtest, ytrain, ytest = train_test_split(Xreg, yreg, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(Xtrain, ytrain)

# Predicting market value
predictions = model.predict(Xtest)
r2 = r2_score(ytest, predictions)

# Creating the plot
plt.figure(figsize=(8, 6))
plt.scatter(
    Xtest["goals90"],
    ytest,
    alpha=0.5,
    label="Actual Values"
)

line = pd.DataFrame({"goals90": np.linspace(Xtest["goals90"].min(),Xtest["goals90"].max(),100)})
plt.plot(
    line["goals90"],
    model.predict(line),
    color="red",
    label="Regression Line"
)

plt.xlabel("Goals per 90 Minutes")
plt.ylabel("Log Market Value")
plt.title(f"Goals vs. Market Value (R² = {r2:.3f})")
plt.legend()
plt.tight_layout()
plt.savefig("assets/regression.png")
plt.show()

print("R-squared:", r2)


