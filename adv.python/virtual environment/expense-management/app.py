import matplotlib.pyplot as plt
import pandas as pd
import openpyxl 
import statistics
#To read excel sheet 
df=pd.read_excel('expense.xlsx',engine='openpyxl')
print(df)
#calculate all data of excel using python 
print("Maximum expense :",df['Total'].max())
print("Minimum expense :",df['Total'].min())
print("Average expense :",df['Total'].mean())
print("Total expense :",df['Total'].sum())
print("Median expense :",statistics.median(df['Total']))
print("Mode :",statistics.mode(df['Total']))
#catergory wise expense
category_expense = df.groupby('Category')['Total'].sum()
print(category_expense)