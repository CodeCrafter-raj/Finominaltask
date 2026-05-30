# app/test_loader.py

from core.data_loader import load_data

data = load_data()

print("\nReturns Matrix")
print(data["returns_matrix"].head())

print("\nFactor Matrix")
print(data["factor_matrix"].head())