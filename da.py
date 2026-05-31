import streamlit as st
import pandas as pd
import plotly.express as px

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Credit Risk Dashboard",
    layout="wide"
)

st.title("Credit Risk Assessment Dashboard")

# =========================
# LOAD DATA
# =========================

df = pd.read_csv("loan_risk_dataset.csv")

# =========================
# FILTERS
# =========================

st.sidebar.header("Filters")

age_filter = st.sidebar.slider(
    "age",
    int(df["age"].min()),
    int(df["age"].max()),
    (
        int(df["age"].min()),
        int(df["age"].max())
    )
)

salary_filter = st.sidebar.slider(
    "Monthly Salary",
    int(df["salary"].min()),
    int(df["salary"].max()),
    (
        int(df["salary"].min()),
        int(df["salary"].max())
    )
)

debt_filter = st.sidebar.slider(
    "Debt Level",
    int(df["debt"].min()),
    int(df["debt"].max()),
    (
        int(df["debt"].min()),
        int(df["debt"].max())
    )
)

exp_filter = st.sidebar.slider(
    "Years Experience",
    int(df["work_years"].min()),
    int(df["work_years"].max()),
    (
        int(df["work_years"].min()),
        int(df["work_years"].max())
    )
)

status_filter = st.sidebar.multiselect(
    "Loan Status",
    options=[0,1],
    default=[0,1]
)

# =========================
# APPLY FILTERS
# =========================

filtered = df[
    (df["age"].between(age_filter[0],age_filter[1])) &
    (df["salary"].between(
        salary_filter[0],
        salary_filter[1]
    )) &
    (df["debt"].between(
        debt_filter[0],
        debt_filter[1]
    )) &
    (df["work_years"].between(
        exp_filter[0],
        exp_filter[1]
    )) &
    (df["approved"].isin(status_filter))
]

# =========================
# CUSTOMER OVERVIEW
# =========================

st.header("Customer Overview")

total_customers = len(filtered)

approved = len(
    filtered[
        filtered["approved"]==1
    ]
)

rejected = len(
    filtered[
        filtered["approved"]==0
    ]
)

approval_rate = (
    approved /
    total_customers
)*100

avg_salary = filtered[
    "salary"
].mean()

avg_debt = filtered[
    "debt"
].mean()

c1,c2,c3,c4,c5,c6 = st.columns(6)

c1.metric(
    "Total Customers",
    total_customers
)

c2.metric(
    "Approved",
    approved
)

c3.metric(
    "Rejected",
    rejected
)

c4.metric(
    "Approval %",
    round(
        approval_rate,
        2
    )
)

c5.metric(
    "Avg Salary",
    round(
        avg_salary,
        2
    )
)

c6.metric(
    "Avg Debt",
    round(
        avg_debt,
        2
    )
)

# # =========================
# # HISTOGRAMS
# # =========================

col1,col2 = st.columns(2)

with col1:

    fig_age = px.histogram(
        filtered,
        x="age",
        color="approved",
        barmode="group",

        title="Age Distribution",
        color_discrete_sequence=["#A6A6A6","#1F4E79"]
    )

    st.plotly_chart(
        fig_age,
        use_container_width=True
    )

with col2:

    fig_salary = px.histogram(
        filtered,
        x="salary",
        color="approved",
        barmode="group",
        title="Salary Distribution",
        color_discrete_sequence=["#A6A6A6","#1F4E79"]

    )

    st.plotly_chart(
        fig_salary,
        use_container_width=True
    )

col3,col4 = st.columns(2)

with col3:

    fig_debt = px.histogram(
        filtered,
        x="debt",
        title="Debt Distribution",
        color="approved",
        barmode="group",
        color_discrete_sequence=["#A6A6A6","#1F4E79"]
    )

    st.plotly_chart(
        fig_debt,
        use_container_width=True
    )

with col4:

    fig_exp = px.histogram(
        filtered,
        x="work_years",
        color="approved",
        barmode="group",
        title="Experience Distribution",
        color_discrete_sequence=["#A6A6A6","#1F4E79"]
    )

    st.plotly_chart(
        fig_exp,
        use_container_width=True
    )

# # =========================
# # PREVIOUS LOANS
# # =========================

# fig_loans = px.bar(
#     filtered,
#     x="loans_count",
#     title="Previous Loans",
#     color_discrete_sequence=[#1F4E79]
# )

# st.plotly_chart(
#     fig_loans,
#     use_container_width=True
# )

# # =========================
# # CREDIT RISK ANALYSIS
# # =========================

st.header(
    "Credit Risk Analysis"
)

importance = pd.DataFrame({

"Feature":[
"debt",
"Salary",
"Loans_count",
"work_years",
"Age"
],

"Importance":[
0.168,
0.305,
0.131,
0.164,
0.230
]

})
importance=importance.sort_values(by="Importance",ascending=True)
fig_imp = px.bar(

importance,

x="Importance",

y="Feature",

orientation="h",
color_discrete_sequence=["#1F4E79"],
title="Feature Importance"

)

st.plotly_chart(
    fig_imp,
    use_container_width=True
)

# # =========================
# # DEBT VS APPROVAL
# # =========================

# approval_by_debt = filtered.groupby(
#     "debt"
# )["Loan_Approved"].mean()

# approval_by_debt = approval_by_debt.reset_index()

# fig_debt_approval = px.line(

# approval_by_debt,

# x="debt",

# y="Loan_Approved",

# title="Debt Level vs Approval Rate"

# )

# st.plotly_chart(
#     fig_debt_approval,
#     use_container_width=True
# )

# # =========================
# # DATA PREVIEW
# # =========================

# st.header(
#     "Customer Data"
# )

# st.dataframe(filtered)