import os
import boto3
from lambdas.common.bedrock_event_parser import extract_parameters

dynamodb = boto3.resource("dynamodb")
TABLE_NAME = os.getenv("ROOM_AVAILABILITY_TABLE")

def lambda_handler(event, context):
    params = extract_parameters(event)

    check_in_date = params.get("checkInDate")
    room_type = params.get("roomType")

    if not check_in_date or not room_type:
        return {
            "error": "Missing required parameters: checkInDate, roomType"
        }

    if not TABLE_NAME:
        return {
            "error": "ROOM_AVAILABILITY_TABLE environment variable not set"
        }

    table = dynamodb.Table(TABLE_NAME)

    response = table.get_item(
        Key={
            "date": check_in_date,
            "roomType": room_type
        }
    )

    item = response.get("Item")

    if not item:
        return {
            "date": check_in_date,
            "roomType": room_type,
            "roomsAvailable": 0
        }

    return {
        "date": item["date"],
        "roomType": item["roomType"],
        "roomsAvailable": int(item.get("roomInventory", 0))
    }
