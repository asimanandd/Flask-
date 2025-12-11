from pymongo import MongoClient
import certifi

print("Starting test_mongo.py...")

MONGO_URI = "mongodb+srv://asimanand501_db_user:NtFvpfTNZxNAyDc2@cluster0.yybqri7.mongodb.net/?appName=Cluster0"  

client = MongoClient(MONGO_URI, tlsCAFile=certifi.where())

try:
    client.admin.command("ping")
    print("✅ MongoDB Connected Successfully!")
except Exception as e:
    print("❌ Connection failed:")
    print(e)
