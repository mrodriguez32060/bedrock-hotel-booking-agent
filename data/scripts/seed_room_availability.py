import json
import os
import boto3
from botocore.exceptions import ClientError

TABLE_NAME = os.getenv("ROOM_AVAILABILITY_TABLE")
SEED_FILE = os.getenv(
    "SEED_FILE",
    "data/seed-data/hotel_room_availability_seed.json"
)

if not TABLE_NAME:
    raise ValueError(
        "ROOM_AVAILABILITY_TABLE environment variable is not set"
    )

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(TABLE_NAME)

def load_seed_data(path):
    with open(path, "r") as f:
        return json.load(f)

def seed_table(items):
    for item in items:
        try:
            table.put_item(
                Item={
                    "date": item["date"],
                    "roomType": item["roomType"],
                    "roomInventory": int(item["roomInventory"])
                }
            )
            print(
                f"Inserted: {item['date']} | "
                f"{item['roomType']} | "
                f"{item['roomInventory']}"
            )
        except ClientError as e:
            print(
                f"Failed to insert {item}: {e.response['Error']['Message']}"
            )

if __name__ == "__main__":
    data = load_seed_data(SEED_FILE)
    seed_table(data)
    print("Seeding complete.")
