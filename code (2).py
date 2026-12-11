
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
sns.set_theme(style="whitegrid")


df = pd.read_csv("Titanic-Dataset.csv")
df.head()

print(df.shape)
df.info()
print(df.isnull().sum())

df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])
df = df.drop(columns="Cabin")



print(df.describe())
print(df.select_dtypes("number").median())
print(df.select_dtypes("number").skew())



df[["Age", "Fare", "SibSp", "Parch"]].hist(bins=30, figsize=(10, 7))
plt.tight_layout()
plt.show()



cols = ["Age", "Fare", "SibSp", "Parch"]
fig, axes = plt.subplots(1, 4, figsize=(14, 4))
for ax, c in zip(axes, cols):
    sns.boxplot(y=df[c], ax=ax)
    plt.tight_layout()
    plt.show()


corr = df.select_dtypes("number").drop(columns="PassengerId").corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.show()



sns.pairplot(df[["Survived", "Pclass", "Age", "Fare"]].dropna(), hue="Survived")
plt.show()





fig, axes = plt.subplots(1, 3, figsize=(14, 4))
for ax, c in zip(axes, ["Sex", "Pclass", "Embarked"]):
    sns.barplot(x=c, y="Survived", data=df, ax=ax)
    plt.tight_layout()
    plt.show()

    print(df.groupby("Sex")["Survived"].mean())
    print(df.groupby("Pclass")["Survived"].mean())


import plotly.express as px

fig = px.scatter(df, x="Age", y="Fare", color="Survived", hover_data=["Sex", "Pclass"])
fig.show()


