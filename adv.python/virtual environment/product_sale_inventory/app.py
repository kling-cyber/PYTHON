import matplotlib.pyplot as plt
import pandas as pd
import openpyxl 
import statistics
#To read excel sheet 
df=pd.read_excel('sales.xlsx',engine='openpyxl')
print(df)
print("Maximum profit :",df['Gross Profit'].max())
print("Minimum profit :",df['Gross Profit'].min())
print("Average profit :",df['Gross Profit'].mean())