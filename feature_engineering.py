
import pandas as pd
# import os

df = pd.read_csv("data/raw_hr_data.csv")

#making new columans for carreer progression analysis

#promotion gap ratio
df["Promotion_Gap_Ratio"] = df["YearsSinceLastPromotion"]/df["YearsAtCompany"].replace(0,1)

#role stagnation
df["Role_Stagnation_Index"] = df["YearsInCurrentRole"]/df["YearsAtCompany"].replace(0,1)

#training intensity score
df["Training_Intensity_Score"] = df["TrainingTimesLastYear"]/df["YearsAtCompany"].replace(0,1)

#manger stability 
df["Manager_Stability_Indicator"]= df["YearsWithCurrManager"]/df["YearsAtCompany"].replace(0,1)

print(df[["Promotion_Gap_Ratio", "Role_Stagnation_Index","Training_Intensity_Score","Manager_Stability_Indicator"]].describe())

# os.makedirs("outputs", exist_ok=True)
df.to_csv("outputs/data_with_features.csv", index=False)
print("Features added and files saved...")