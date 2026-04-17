import pandas as pd
import os

print("--- STARTING ACTIVITY II: FILE INGESTION ---")

# 1. CSV (Comma Separated Values)
# Creating a sample CSV
df_sample = pd.DataFrame({'ID': [1, 2, 3], 'Product': ['Laptop', 'Mouse', 'Keyboard'], 'Price': [1000, 25, 50]})
df_sample.to_csv('source_data.csv', index=False)
# Ingesting
csv_data = pd.read_csv('source_data.csv')
print("\n[1] CSV Ingested Successfully:")
print(csv_data.head())

# 2. MICROSOFT EXCEL
# Ingesting
df_sample.to_excel('source_data.xlsx', index=False)
excel_data = pd.read_excel('source_data.xlsx')
print("\n[2] Excel Ingested Successfully:")
print(excel_data.head())

# 3. XML (Extensible Markup Language)
# Creating a simple XML
xml_content = """<root>
    <item><ID>1</ID><Product>Laptop</Product><Price>1000</Price></item>
    <item><ID>2</ID><Product>Mouse</Product><Price>25</Price></item>
</root>"""
with open('source_data.xml', 'w') as f:
    f.write(xml_content)
# Ingesting
xml_data = pd.read_xml('source_data.xml')
print("\n[3] XML Ingested Successfully:")
print(xml_data)

# 4. APACHE PARQUET
# This is a columnar format used in Big Data (like Hadoop/Spark)
df_sample.to_parquet('source_data.parquet')
# Ingesting
parquet_data = pd.read_parquet('source_data.parquet')
print("\n[4] Parquet Ingested Successfully:")
print(parquet_data.head())

print("\n--- ALL FILES INGESTED SUCCESSFULLY ---")