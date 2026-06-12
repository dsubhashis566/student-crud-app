import boto3
from botocore.exceptions import ClientError
from typing import List, Dict, Optional

# Initialize DynamoDB client
dynamodb = boto3.resource(
    'dynamodb',
    region_name='us-east-1',  # Change to your region
    # For local DynamoDB, use: endpoint_url='http://localhost:8000'
)

TABLE_NAME = 'Students'

def get_table():
    """Get or create the Students table"""
    try:
        table = dynamodb.Table(TABLE_NAME)
        table.load()
        return table
    except ClientError as e:
        if e.response['Error']['Code'] == 'ResourceNotFoundException':
            # Create table if it doesn't exist
            table = dynamodb.create_table(
                TableName=TABLE_NAME,
                KeySchema=[
                    {'AttributeName': 'student_id', 'KeyType': 'HASH'}
                ],
                AttributeDefinitions=[
                    {'AttributeName': 'student_id', 'AttributeType': 'S'}
                ],
                BillingMode='PAY_PER_REQUEST'
            )
            table.wait_until_exists()
            return table
        raise

def create_student(student_data: dict) -> dict:
    """Create a new student"""
    table = get_table()
    table.put_item(Item=student_data)
    return student_data

def get_student(student_id: str) -> Optional[dict]:
    """Get a student by ID"""
    table = get_table()
    response = table.get_item(Key={'student_id': student_id})
    return response.get('Item')

def get_all_students() -> List[dict]:
    """Get all students"""
    table = get_table()
    response = table.scan()
    return response.get('Items', [])

def update_student(student_id: str, updates: dict) -> Optional[dict]:
    """Update a student"""
    table = get_table()
    
    # Build update expression
    update_expr = "SET " + ", ".join([f"{k} = :{k}" for k in updates.keys()])
    expr_values = {f":{k}": v for k, v in updates.items()}
    
    try:
        response = table.update_item(
            Key={'student_id': student_id},
            UpdateExpression=update_expr,
            ExpressionAttributeValues=expr_values,
            ReturnValues='ALL_NEW'
        )
        return response.get('Attributes')
    except ClientError:
        return None

def delete_student(student_id: str) -> bool:
    """Delete a student"""
    table = get_table()
    try:
        table.delete_item(Key={'student_id': student_id})
        return True
    except ClientError:
        return False
