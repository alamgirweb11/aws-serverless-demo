import json
import boto3
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
table_name = 'YOUR_DYNAMODB_TABLE_NAME'
table = dynamodb.Table(table_name)

def lambda_handler(event, context):
    for record in event['Records']:
        message_body = json.loads(record['body'])
        item = {'userId': record['messageId'], 'name': message_body['name'], 'email': message_body['email'], 'password': message_body['password'], 'regiDate': datetime.now().isoformat()}
        table.put_item(Item=item)
    return {'statusCode': 200, 'body': json.dumps({'message': 'User Registration info processed successfully'})}
