import boto3
import json
import hashlib

print('Loading function')

client = boto3.client('dynamodb')
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table('urlMapping2')
tableName = 'urlMapping2'


def handler(event, context):

    if event['body']: 
        r_body = json.loads(event['body'])

        if r_body["longUrl"]: 

            long_url = r_body["longUrl"]
            short_url = hashlib.md5(long_url.encode()).hexdigest()

        
            for i in range(7, len(short_url)):
                res=table.get_item(Key={'s_url': short_url[:i]})
                try:
                    res['Item']
                except KeyError: ## store in db
                    short_url = short_url[:i]
                    break  
            table.put_item(
                Item={
                    's_url': short_url,
                    'l_url': long_url
                }
            )

            return {
                'statusCode': 200,
                'body': json.dumps({"shortenedUrl": short_url})
                }
        
    else: 
        s_url = event["pathParameters"]["short_url"]

        l_url = table.get_item(
            Key={
                's_url': s_url
            })
        
        
        return {
                'statusCode': 302,
                'headers': {
                    'Location': l_url["Item"]["l_url"]
                }
            }    
    