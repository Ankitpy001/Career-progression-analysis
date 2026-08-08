import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import adjusted_rand_score
import matplotlib.pyplot as plt

pd.set_option("display.max_columns", None)
pd.set_option("display.width", None)

df = pd.read_csv("outputs/data_with_features.csv")
print(df.shape)

#Features which is using in clustering
features = ["Promotion_Gap_Ratio","Role_Stagnation_Index","Training_Intensity_Score","Manager_Stability_Indicator","YearsAtCompany","JobLevel"]
X = df[features].copy()

scaler = StandardScaler()
X_scaled= scaler.fit_transform(X)

#visulizing how many clusters are right by using elbow method
inertia=[]
for k in range(2,10):
    km = KMeans(n_clusters=k, random_state=42,n_init=10)
    km.fit(X_scaled)
    inertia.append(km.inertia_)

plt.figure(figsize=(7,4))
plt.plot(range(2,10), inertia, marker="o")
plt.xlabel("k")
plt.ylabel("inertia")
plt.title("Elbow Method")
plt.savefig("outputs/elbow_method.png")
plt.show()

print(inertia)

#Curve is more flat after 5 in graph so here i am using 5 clusters
k = 5
kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
df["Career_Cluster"] = kmeans.fit_predict(X_scaled)
print(df["Career_Cluster"].value_counts())

#let's see what the profile of each cluster looks like
cluster_profile = df.groupby("Career_Cluster")[features].mean()
cluster_profile["Count"]=df["Career_Cluster"].value_counts()
print(cluster_profile)

#here I am also applying hierarchical clustering to validate
hier=AgglomerativeClustering(n_clusters=k)
df["Career_Cluster_Hierarchical"] = hier.fit_predict(X_scaled)

score= adjusted_rand_score(df["Career_Cluster"], df["Career_Cluster_Hierarchical"])
print("rand score: ", score)

#now naming the clusters on the based on their profile
cluster_names ={
    2: "New Joiners",
    1: "Steady Growth",
    0: "Senior Stable Employees",
    4: "Slowing Down Mid Career",
    3: "High Stagnation Risk"
}
df["Career_Cluster_Label"] = df["Career_Cluster"].map(cluster_names)
print(df["Career_Cluster_Label"].value_counts())

df.to_csv("outputs/data_with_clusters.csv", index=False)
print("cluster done...")