2+4
from gettext import install

import pandas
import numpy
import sklearn
import matplotlib
Devika=pandas.read_excel("s3_july(2026).xlsx")
import openpyxl
print(Devika.head())
data = pandas.read_excel("s3_july(2026).xlsx")
print("First Five Rows")
print(data.head())
print("\nDataset Shape")
print(data.shape)
print("\nColumn Names")
print(data.columns.tolist())
