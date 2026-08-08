# # %%
# import pandas as pd
# import os

# pd.set_option('display.max_columns', None)
# pd.set_option('display.width', None)

# os.makedirs("outputs", exist_ok=True)

# df = pd.read_csv("outputs/data_final.csv")
# print(df.shape)

# # %%
# # KPI 4: Training Need Indicator
# # Agar Training_Intensity_Score low hai (bottom 33%), toh training ki zarurat flag karo

# training_low_threshold = df['Training_Intensity_Score'].quantile(0.33)

# df['Training_Need_Indicator'] = df['Training_Intensity_Score'].apply(
#     lambda x: 'High Need' if x <= training_low_threshold else 'Adequate'
# )

# print(df['Training_Need_Indicator'].value_counts())

# # %%
# # KPI 5: Manager Stability Impact
# # Manager_Stability_Indicator low hai matlab manager frequently badla hai — 
# # ye leadership continuity ka issue signal karta hai

# manager_low_threshold = df['Manager_Stability_Indicator'].quantile(0.33)

# df['Manager_Stability_Impact'] = df['Manager_Stability_Indicator'].apply(
#     lambda x: 'Unstable (Frequent Manager Change)' if x <= manager_low_threshold else 'Stable'
# )

# print(df['Manager_Stability_Impact'].value_counts())

# # %%
# # Final KPI Summary Table (ye research paper mein directly use ho sakti hai)

# kpi_summary = pd.DataFrame({
#     'KPI': ['Career Cluster', 'Promotion Gap Score', 'Retention Opportunity Index',
#             'Training Need Indicator', 'Manager Stability Impact'],
#     'Description': ['Employee career trajectory type', 'Risk of stagnation',
#                      'Intervention priority', 'Development planning', 'Leadership insight'],
#     'High Priority Count': [
#         df['Career_Cluster_Label'].eq('Promotion-Stalled / High-Risk Stagnation').sum(),
#         df['Promotion_Gap_Score'].eq('High').sum(),
#         df['Retention_Opportunity'].sum(),
#         df['Training_Need_Indicator'].eq('High Need').sum(),
#         df['Manager_Stability_Impact'].eq('Unstable (Frequent Manager Change)').sum()
#     ]
# })

# print(kpi_summary)

# # %%
# df.to_csv("outputs/data_final_with_kpis.csv", index=False)
# print("Final KPIs added, saved successfully! Ready for dashboard.")

import pandas as pd

pd.set_option("display.max_columns",None)
pd.set_option("display.width", None)

df=pd.read_csv("outputs/data_final.csv")
print(df.shape)

#Training need indicator-(Flagging employees with low training intensity(bottom 33%))
training_low_threshold = df["Training_Intensity_Score"].quantile(0.33)
def training_need(x):
    if x<=training_low_threshold:
        return "High Need"
    else:
        return "Adequate"

df["Training_Need_Indicator"] =df["Training_Intensity_Score"].apply(training_need)
print(df["Training_Need_Indicator"].value_counts())

#manager stability impact (Low stability means manager changed frequently)
manager_low_threshold= df["Manager_Stability_Indicator"].quantile(0.33)
def manager_impact(x):
    if x<= manager_low_threshold:
        return "Unstable"
    else:
        return "Stable"

df["Manager_Stability_Impact"] = df["Manager_Stability_Indicator"].apply(manager_impact)
print(df["Manager_Stability_Impact"].value_counts())

#Now putting together a summary of all kpis for the report
kpi_summary =pd.DataFrame({
    "KPI" : ["Career Cluster", "Promotion Gap Score", "Retention Opportunity Index","Training Need Indicator", "Manager Stability Impact"], "Descripition" : [
        "shows which career path type the employee belongs to",
        "shows how much stagnation risk the employee has",
        "shows who should get priority for intervention",
        "shows who needs more training",
        "shows impact of manager continuity"
    ],
    "High_Priority_Count": [
        df["Career_Cluster_Label"].eq("High Stagnation Risk").sum(),
        df["Promotion_Gap_Score"].eq("High").sum(),
        df["Retention_Opportunity"].sum(),
        df["Training_Need_Indicator"].eq("High Need").sum(),
        df["Manager_Stability_Impact"].eq("Unstable").sum()
        ]
})
print(kpi_summary)
df.to_csv("outputs/data_final_with_kpis.csv", index=False)
print("Final kpis added...")