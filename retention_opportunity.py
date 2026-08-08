# # %%
# import pandas as pd
# import os

# pd.set_option('display.max_columns', None)
# pd.set_option('display.width', None)

# os.makedirs("outputs", exist_ok=True)

# df = pd.read_csv("outputs/data_with_risk_scores.csv")
# print(df.shape)

# # %%
# # Retention Opportunity Logic:
# # 1. Attrition == 0 (abhi tak nahi gaya, disengaged nahi)
# # 2. Promotion_Gap_Score Medium ya High hai (stagnation ka signal hai)
# # 3. JobSatisfaction abhi bhi thik-thak hai (bilkul unhappy nahi, isliye intervention se bachaya ja sakta hai)

# df['Retention_Opportunity'] = (
#     (df['Attrition'] == 0) &
#     (df['Promotion_Gap_Score'].isin(['Medium', 'High'])) &
#     (df['JobSatisfaction'] >= 2)
# )

# print(df['Retention_Opportunity'].value_counts())

# # %%
# # Kitne % employees is opportunity zone mein hain
# pct = df['Retention_Opportunity'].mean() * 100
# print(f"Retention Opportunity mein {pct:.1f}% employees hain")

# # %%
# # In employees ka profile dekho — department, cluster, job level ke hisaab se
# opportunity_df = df[df['Retention_Opportunity'] == True]

# print("Department-wise breakdown:")
# print(opportunity_df['Department'].value_counts())

# print("\nCluster-wise breakdown:")
# print(opportunity_df['Career_Cluster_Label'].value_counts())

# print("\nJobLevel-wise breakdown:")
# print(opportunity_df['JobLevel'].value_counts().sort_index())

# # %%
# # Retention Opportunity Index (0-100 scale) — priority ranking ke liye
# # Jitna zyada Risk_Score_Numeric, utna zyada priority (agar opportunity True hai)

# df['Retention_Opportunity_Index'] = df.apply(
#     lambda row: round(row['Risk_Score_Numeric'] * 100, 1) if row['Retention_Opportunity'] else 0,
#     axis=1
# )

# print(df[df['Retention_Opportunity_Index'] > 0]['Retention_Opportunity_Index'].describe())

# # %%
# df.to_csv("outputs/data_final.csv", index=False)
# print("Retention opportunity analysis done, saved successfully!")

import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.width", None)

df =pd.read_csv("outputs/data_with_risk_scores.csv")
print(df.shape)

#Finding employees who havenot left yet but show promotion stagnation signs and their job satisfaction is not too bad either
df["Retention_Opportunity"]=(df["Attrition"]==0) & (df["Promotion_Gap_Score"].isin(["Medium","High"])) & (df["JobSatisfaction"]>=2)
print(df["Retention_Opportunity"].value_counts())

pct = df["Retention_Opportunity"].mean()*100
print("percentage of employees in retention opportunity zone:", round(pct,1), "%")

opportunity_df= df[df["Retention_Opportunity"]==True]

print("department wise breakdown:")
print(opportunity_df["Department"].value_counts())

print("cluster wise breakdown:")
print(opportunity_df["Career_Cluster_Label"].value_counts())

print("joblevel wise breakdown:")
print(opportunity_df["JobLevel"].value_counts().sort_index())

#priority index on 0-100 scale higher risk score employees get higher priority
def retention_index(row):
    if row["Retention_Opportunity"]:
        return round(row["Risk_Score_Numeric"]*100,1)
    else:
        return 0
df["Retention_Opportunity_Index"]=df.apply(retention_index, axis=1)

print(df[df["Retention_Opportunity_Index"]>0]["Retention_Opportunity_Index"].describe())
df.to_csv("outputs/data_final.csv", index=False)
print("Retention opportunity analysis done...")