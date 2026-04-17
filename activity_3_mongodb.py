from pymongo import MongoClient
import pandas as pd

# 1. Connect to MongoDB
# Default local connection string
try:
    client = MongoClient("mongodb://localhost:27017/")
    db = client["coop_assignments"]
    collection = db["sensor_data"]

    print("--- STARTING ACTIVITY III: MONGODB INGESTION ---")

    # 2. CREATE & LOAD DATA (The Source)
    # We create a sample dictionary (JSON-like)
    sample_document = {
        "sensor_id": "SN-99",
        "location": "Nairobi_Campus",
        "readings": [22.5, 23.0, 21.8],
        "status": "active"
    }
    
    # Insert into the collection
    collection.delete_many({}) # Clear old data
    collection.insert_one(sample_document)
    print("\n[1] Data Loaded into MongoDB successfully.")

    # 3. INGEST DATA (The Extraction)
    # We fetch the data back from MongoDB
    retrieved_data = collection.find_one({"sensor_id": "SN-99"})
    
    print("\n[2] Data Ingested from MongoDB:")
    print(retrieved_data)

    # 4. TRANSFORMATION (Bonus: Converting to Pandas)
    # Often in Data Science, we turn Mongo data into a DataFrame
    all_docs = list(collection.find())
    df = pd.DataFrame(all_docs)
    print("\n[3] MongoDB Data transformed into Pandas DataFrame:")
    print(df.drop(columns=['_id'])) # Dropping the internal Mongo ID for cleaner view

except Exception as e:
    print(f"Error connecting to MongoDB: {e}")
    print("Make sure MongoDB Compass/Server is running!")

finally:
    client.close()