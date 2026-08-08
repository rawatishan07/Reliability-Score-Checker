import pandas as pd
import numpy as np

Cust_df = pd.read_excel('Customer_Transactions_and_Reliability_Data.xlsx', sheet_name='Customers')
Trans_df = pd.read_excel('Customer_Transactions_and_Reliability_Data.xlsx', sheet_name='Transactions_Order_History')

Trans_df['Payment Date'] = pd.to_datetime(Trans_df['Payment Date'], errors='coerce')
Trans_df['Delayed Days'] = (Trans_df['Payment Date'] - Trans_df['Due Date']).dt.days
Trans_df['paid_on_time'] = Trans_df['Delayed Days'] <= 0

reliability = Trans_df.groupby('Customer ID').agg(
    Total_Order= ('Customer ID', 'count'),
    Ontime_Payment= ('paid_on_time', 'mean'),
    Avg_Delayed = ('Delayed Days', lambda x: max(0, x.mean())),
    Outstanding = ('Outstanding Amount ($)', 'sum'),
).reset_index()

reliability['Reliability Score'] = (reliability['Ontime_Payment'] * 70) + (30 - (reliability['Avg_Delayed']) * 2).clip(lower=0, upper=100).round(1)

Final_Report= reliability.merge(Cust_df[['Customer Name', 'Customer ID', 'Customer Category']], on='Customer ID', how='left')

def reliablity_check(row):

    category = str(row['Customer Category']).strip()
    score = row['Reliability Score']
    
    if score >= 80 and category == 'Government':
        return "High Reliability"
    elif score >= 85 and category in ['Private', 'Dealer']:
        return "High Reliability"
    elif score >= 60 and category in ['Private', 'Dealer']:
        return "Moderate Reliability"
    else:
        return "Low Reliability"

Final_Report['Risk Category'] = Final_Report.apply(reliablity_check, axis=1)
Final_Report = Final_Report[[
    'Customer ID',
    'Customer Name',
    'Customer Category',
    'Total_Order',
    'Ontime_Payment',
    'Avg_Delayed',
    'Outstanding',
    'Reliability Score',
    'Risk Category'
]]

Final_Report.to_excel('Final_Report_12.xlsx', index=False)
print("Report Generated Successfully")