import json
import boto3
from decimal import Decimal

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Employees')

def lambda_handler(event, context):

    try:

        method = event['httpMethod']

        # CREATE
        if method == 'POST':

            body = json.loads(event['body'])

            table.put_item(
                Item={
                    'employeeId': body['employeeId'],
                    'name': body['name'],
                    'department': body['department'],
                    'salary': Decimal(str(body['salary']))
                }
            )

            return {
                'statusCode': 200,
                'headers': {
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps('Employee Added')
            }

        # GET
        elif method == 'GET':

            response = table.scan()

            return {
                'statusCode': 200,
                'headers': {
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps(response['Items'], default=str)
            }

        # UPDATE
        elif method == 'PUT':

            body = json.loads(event['body'])

            table.update_item(
                Key={
                    'employeeId': body['employeeId']
                },
                UpdateExpression='SET #n=:name, department=:dept, salary=:salary',
                ExpressionAttributeNames={
                    '#n': 'name'
                },
                ExpressionAttributeValues={
                    ':name': body['name'],
                    ':dept': body['department'],
                    ':salary': Decimal(str(body['salary']))
                }
            )

            return {
                'statusCode': 200,
                'headers': {
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps('Employee Updated')
            }

        # DELETE
        elif method == 'DELETE':

            body = json.loads(event['body'])

            table.delete_item(
                Key={
                    'employeeId': body['employeeId']
                }
            )

            return {
                'statusCode': 200,
                'headers': {
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps('Employee Deleted')
            }

    except Exception as e:

        return {
            'statusCode': 500,
            'body': json.dumps(str(e))
        }