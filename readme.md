## Serverless Application Demo with REST API
### AWS services covered:
- AWS Lambda
- DynamoDB
- SQS
- API Gateway
- S3 
### Programming Language:
- Python(Latest Version - 3.13)

## HTML Form & DynamoDB Table Data
<img src="screenshots/registration-form.png" alt="Registration Form" width="400"/>
<img src="screenshots/dynamodb-table.png" alt="Table Data" width="400"/>

# Step: 1

## 1. Create the first Lambda function

1. Create a Lambda function with the following settings
- Name: SubmitFormFunction
- Python 3.13 runtime

2. Add the code from the `SubmitFormFunction.py` file
3. Add the `AmazonSQSFullAccess` permissions policy to the execution role

***you need to come back and add the queue URL shortly***
### Lambda Functions
<img src="screenshots/lambda-function.png" alt="Lambda Function" width="400"/>

## 2. Create the SQS queue

1. Create an SQS queue
2. Use the standard queue type
3. Name it: `NewUserRegiQueue`
4. Copy the queue URL and add it to line 5 of the SubmitFormFunction code
5. Deploy the Lambda function
### SQS
<img src="screenshots/sqs.png" alt="SQS" width="400"/>

## 3. Test user registration information submissions

1. In Lambda create and submit a test event with the following data

```json
{
  "body": "{\"name\":\"Alamgir Hosen\",\"email\":\"alamgir@example.com\",\"password\":\"pass1234\"}"
}
```

2. Go to SQS and poll for messages - you should see a message waiting the queue

## 4. Create the processing function

1. Create a Lambda function with the following settings
- Name: RegiInfoProcessFunction
- Python 3.13 runtime

2. Add the code from the `RegiInfoProcessFunction.py` file
3. Add the `AmazonSQSFullAccess` and `AmazonDynamoDBFullAccess` permissions policies to the execution role

## 5. Create the DynamoDB table

1. Create a DynamoDB table with the following settings
- Name: users
- Primary key: userId

## 6. Deploy and test the application

1. Add the table name to line 6 of the RegiInfoProcessFunction function code
2. Go to SQS and configure a Lambd trigger and specify the RegiInfoProcessFunction
3. Check the DynamoDB table to see if the first test event was processed
4. Test using the CLI. Using CloudShell create a file named `input.json` with the following contents

```json
{
  "body": "{\"name\":\"Abir Ahmed\",\"email\":\"abir@example.com\",\"password\":\"pass1234\"}"
}
```

5. Invoke the function:

```bash
aws lambda invoke --function-name <function-name> --payload fileb://input.json output.json
```

# Step: 2

## 1. Create the API

1. Create a REST API in the API Gateway Console named `UserRegiAPI`
2. Create a new resource `/users` and enable CORS
3. Create a `POST` method for `/users` integrated with the `SubmitFormFunction`
4. Enable a Lambda proxy integration
5. Click back up to the `/users` resource and click "Enable CORS"
6. Select all CORS options
7. Deploy your API to a new stage named `live` or anything you want
8. Update the invoke URL in the index.html file where called api endpoint `API_ENDPOINT`

***note, the invoke URL where you called API endpoint(fetch('https://of11qxg57i.execute-api.ap-south-1.amazonaws.com/live/users')) should include /live/users on the end and look like this example***

'https://of11qxg57i.execute-api.ap-south-1.amazonaws.com/live/users'

### API & CORS
<img src="screenshots/rest-api.png" alt="rest-api" width="400"/>
<img src="screenshots/cors.png" alt="cors" width="400"/>

## 2. Create the static website bucket and test the application

1. In Amazon S3 create a bucket
2. Configure the bucket for static website hosting
3. Set the default document to `index.html`
4. Enable public access using a bucket policy

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "PublicReadGetObject",
            "Effect": "Allow",
            "Principal": "*",
            "Action": "s3:GetObject",
            "Resource": "<BUCKET-ARN>/*"
        }
    ]
}
```
5. Upload the edited index.html that has the API endpoint URL configured
6. Navigate to the static website endpoint
### S3 Bucket
<img src="screenshots/s3-bucket.png" alt="s3-bucket" width="400"/>

7. Submit some user registration information and check it is added to the DynamoDB table
8. If you do not receive an "Data submitted successfully!" response, use your browsers Developer Tools to troubleshoot, most likely, it’s a CORS error 🐸