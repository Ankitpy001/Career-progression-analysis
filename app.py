import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Career Progression & Retention Dashboard", layout="wide")
df = pd.read_csv("outputs/data_final_with_kpis.csv")

st.title("Career Progression & Promotion Gap Analysis")
st.markdown("Retention Optimization Dashboard :- Palo Alto Networks")

#Sidebar filters
st.sidebar.header("Filters")

dept_filter = st.sidebar.multiselect("Department", options=df["Department"].unique(), default=df["Department"].unique())
role_filter =st.sidebar.multiselect("Job Role", options=df["JobRole"].unique(), default=df["JobRole"].unique())
cluster_filter=st.sidebar.multiselect("Career Cluster", options=df["Career_Cluster_Label"].unique(), default=df["Career_Cluster_Label"].unique())
gap_threshold=st.sidebar.slider("Minimum Promotion Gap Ratio", 0.0,1.0,0.0,0.05)

#applying all filters together
filtered_df=df[(df["Department"].isin(dept_filter)) & (df["JobRole"].isin(role_filter)) & (df["Career_Cluster_Label"].isin(cluster_filter)) & (df["Promotion_Gap_Ratio"] >= gap_threshold)]

st.sidebar.write("Showing", len(filtered_df), "of", len(df), "employees")


#top level metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Employees", len(filtered_df))
col2.metric("High Promotion Gap", int((filtered_df["Promotion_Gap_Score"]=="High").sum()))
col3.metric("Retention Opportunities", int(filtered_df["Retention_Opportunity"].sum()))
col4.metric("Attrition Rate", str(round(filtered_df["Attrition"].mean()*100,1))+"%")

st.markdown("___")

tab1,tab2,tab3,tab4 =st.tabs(["Career Path Clustering", "Promotion Gap Monitor", "Retention Opportunity Panel", "Managerial Insight"])
with tab1:
    st.subheader("Cluster Distribution")
    cluster_counts = filtered_df["Career_Cluster_Label"].value_counts().reset_index()
    cluster_counts.columns= ["Cluster","Count"]
    fig1= px.bar(cluster_counts, x="Cluster", y="Count", color="Cluster", title="Employee Count By Career Cluster")
    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("Career Pattern Summary")
    summary = filtered_df.groupby("Career_Cluster_Label")[["Promotion_Gap_Ratio", "Role_Stagnation_Index","Training_Intensity_Score","Manager_Stability_Indicator","YearsAtCompany","JobLevel"]].mean().round(2)
    st.dataframe(summary, use_container_width=True)

with tab2:
    st.subheader("High Promotion Gap Employees")
    high_gap= filtered_df[filtered_df["Promotion_Gap_Score"]=="High"]
    st.dataframe(high_gap[["Age","Department","JobRole","JobLevel","YearsAtCompany","YearsSinceLastPromotion","Promotion_Gap_Ratio","Career_Cluster_Label"]],use_container_width=True)
    st.subheader("Role Level Stagnation")
    role_stagnation= filtered_df.groupby("JobRole")["Role_Stagnation_Index"].mean().sort_values(ascending=False).reset_index()
    fig2=px.bar(role_stagnation, x="JobRole", y="Role_Stagnation_Index",title="Average Role Stagnation By Job Role")
    st.plotly_chart(fig2, use_container_width=True)

with tab3:
    st.subheader("Employees Needing Career Intervention")
    opportunity_employees=filtered_df[filtered_df["Retention_Opportunity"]==True].sort_values("Retention_Opportunity_Index", ascending=False)
    st.dataframe(opportunity_employees[["Age","Department","JobRole","JobLevel","Career_Cluster_Label","Promotion_Gap_Score","Retention_Opportunity_Index"]], use_container_width=True)
    st.subheader("Suggested Actions")
    st.write("High promotion gap with low training score - needs targeted training")
    st.write("High role stagnation - consider role rotation")
    st.write("Top 20% retention index - immediate promotion review needed")

with tab4:
    st.subheader("Manager Tenure Vs Career Growth")
    fig3=px.scatter(filtered_df, x="YearsWithCurrManager",y="Role_Stagnation_Index", color="Career_Cluster_Label",title="Manager Tenure Vs Role Stagnation")
    st.plotly_chart(fig3, use_container_width=True)

    st.subheader("Team Level Stagnation")
    manager_stability=filtered_df.groupby("Manager_Stability_Impact").agg(Avg_Role_Stagnation=("Role_Stagnation_Index","mean"),Employee_Count=("Age","count")).round(2)
    st.dataframe(manager_stability, use_container_width=True)