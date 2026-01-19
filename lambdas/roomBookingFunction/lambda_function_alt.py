import os
import uuid
import boto3
from lambdas.common.bedrock_event_parser import extract_parameters

dynamodb = boto3.resource("dynamodb")
TABLE_NAME = os.getenv("ROOM_BOOKING_TABLE")

def lambda_handler(event, context):
    params = extract_parameters(event)

    check_in_date = params.get("checkInDate")
    room_type = params.get("roomType")
    guest_name = params.get("guestName")
    number_of_nights = params.get("numberOfNights")

    if not all([check_in_date, room_type, guest_name, number_of_nights]):
        return {
            "error": "Missing required booking parameters"
        }

    if not TABLE_NAME:
        return {
            "error": "ROOM_BOOKING_TABLE environment variable not set"
        }

    booking_id = f"BK-{uuid.uuid4().hex[:8]}"

    table = dynamodb.Table(TABLE_NAME)

    table.put_item(
        Item={
            "bookingID": booking_id,
            "checkInDate": check_in_date,
            "roomType": room_type,
            "guestName": guest_name,
            "numberOfNights": int(number_of_nights)
        }
    )

    return {
        "bookingID": booking_id,
        "status": "CONFIRMED"
    }
