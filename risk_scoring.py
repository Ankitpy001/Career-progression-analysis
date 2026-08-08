import pandas as pd 

pd.set_option("display.max_columns", None)
pd.set_option("display.width",None)

df=pd.read_csv("outputs/data_with_clusters.csv")
print(df.shape)

#making formula for calculating risk score
def calculate_risk_score(row):
    score=(row["Promotion_Gap_Ratio"]*0.35) + (row["Role_Stagnation_Index"]*0.35) + ((1-min(row["Training_Intensity_Score"],1))*0.3)
    return score

df["Risk_Score_Numeric"] = df.apply(calculate_risk_score, axis=1)
print(df["Risk_Score_Numeric"].describe())

#Now using percentile insted of fixed number for decscribe in low, medium and high
low_threshold = df["Risk_Score_Numeric"].quantile(0.33)
high_threshold =  df["Risk_Score_Numeric"].quantile(0.66)
print("low threshold",low_threshold)
print("high threshold", high_threshold)

def categorize_risk(score):
    if score <= low_threshold:
        return "Low"
    elif score <= high_threshold:
        return "Medium"
    else:
        return "High"

df["Promotion_Gap_Score"]=df["Risk_Score_Numeric"].apply(categorize_risk)
print(df["Promotion_Gap_Score"].value_counts())

#cheching that cluster and risk score is matching or not 
risk_by_cluster =pd.crosstab(df["Career_Cluster_Label"], df["Promotion_Gap_Score"])
print(risk_by_cluster)

df.to_csv("outputs/data_with_risk_scores.csv", index=False)
print("risk scoring done...")