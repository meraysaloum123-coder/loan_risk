import pandas as pd
from transformers import pipeline

# ==========================================
# Part 1: Load Data
# ==========================================
df = pd.read_csv("loan_risk_dataset.csv")
print("First Rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

max_work=df.sort_values("work_years").head(5)

max_debt=df.sort_values("debt").head(5)

max_salary=df.sort_values("salary").head(5)





# ==========================================
# Part 5: Generative AI Integration
# ==========================================

generator = pipeline(
    "text-generation",
    model="deepseek-ai/DeepSeek-V4-Pro"
)

prompt = f"""
You are a bank transsaction expret.

Top 5  of experince

{max_work} 

Top 5 of debt

{max_debt}

and Top 5 of  salary

{max_salary}

Write a short report  for data analysis fpr bimo bank
"""

response = generator(
    prompt,
    max_length=300
)

print("\n===== AI REPORT =====\n")

print(
    response[0]["generated_text"]
)


