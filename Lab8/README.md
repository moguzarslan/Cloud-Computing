# 2025-8-7
# CCBDA Lab 8 Mehmet Oğuz Arslan Quinchi Chen
## Task 8.1
This task is a hands-on way to learn how to build a fully serverless web app using AWS tools like Lambda, API Gateway, and DynamoDB. We create a basic REST API for doing CRUD operations (Create, Read, Update, Delete) and connect it to a simple web page. 
### Task Summary:
- Set up a DynamoDB table  
- Write and deploy a Python Lambda function  
- Connect it to an API Gateway  
- Create routes for CRUD operations  
- Build a basic web page with JavaScript to interact with the API  
- Use CloudWatch for logs  
- Automate everything with a deployment script  

It was an pretty straightforward to deploy and run everything because there was a **deploy.sh** file that makes everything automatically only think it remained was observing how the app was working and implement extra solutions for the questions (Undo deployment script, github actions).
### Questions:
###  Question 1: Play with the application and with AWS CloudWatch logs that you have obtained. Share your insights.
After observing logs on CloudWatch with Live Tail, we changed the log lever from **INFO** to **DEBUG** to see the debug codes generated in our lambda function, and we successfully observed debug logs of responses from aws to the application

<p align="center">
  <img src="img/crud/debug_logs_lambda_8.png" alt="Detailed debug logs from AWS CloudWatch showing request and response metadata for API calls.">
</p>
<p align="center"><strong>Figure 1:</strong> Live debug logs from CloudWatch – Lambda function responses and API interaction.</p>

### Question 2: Assess the current version of the web application against each of the twelve factor application.

| Factor                     | How It’s Achieved or Not in This App                                              |
|----------------------------|-----------------------------------------------------------------------------------|
| **1. Codebase**            | Single repo holds all code and configs; suitable for version control (e.g., Git). | 
| **2. Dependencies**        | Dependencies are defined in `requirements.txt` and bundled during deployment.     | 
| **3. Config**              | Uses `.env` file to separate config from code (e.g., region, table name).         | 
| **4. Backing Services**    | DynamoDB is treated as a replaceable external service.                            | 
| **5. Build, Release, Run** | All steps are combined in github action.                                          | 
| **6. Processes**           | Lambda runs as a stateless function; each request is handled independently.       | 
| **7. Port Binding**        | Exposed through API Gateway; no hardcoded port binding needed.                    | 
| **8. Concurrency**         | Lambda scales automatically for each request; handles high traffic well.          | 
| **9. Disposability**       | Fast startup, auto-scaling, and clean shutdown behavior are native to Lambda.     |
| **10. Dev/prod parity**    | There is no seperation for environments.                                          | 
| **11. Logs**               | Logs go to CloudWatch and are accessible for debugging and monitoring.            | 
| **12. Admin processes**    | No explicit admin scripts other than deployment and cleanup                       | 

### Question 3: Create a new administrative shell script that removes all the AWS assets that have been created (tables, functions, API Gateway,...).
We implemented the [undo_deployment.sh](crud/undo_deployment.sh) script for:

- Deleting API Gateway
- Deleting Lambda function
- Deleting DynamoDb

This way we also have fast and easy way to undo our deployments just like we have it while deploying.
``` bash
#!/bin/bash

set -e

source $1

# Load saved variables
TABLE=$(jq -r '.table' variables.json)
API_ID=$(jq -r '.url' variables.json | cut -d/ -f3 | cut -d. -f1)
STAGE="production"

echo "Deleting API Gateway: $API_ID"
aws apigatewayv2 delete-api \
  --api-id ${API_ID} \
  --region ${REGION}

echo "Deleting Lambda Function: $LAMBDA"
aws lambda delete-function \
  --function-name ${LAMBDA} \
  --region ${REGION}

echo "Deleting DynamoDB Table: $TABLE"
aws dynamodb delete-table \
  --table-name ${TABLE} \
  --region ${REGION}

echo "Cleanup complete!"

```
<p align="center">
  <img src="img/crud/github_actions_lambda.png" alt="Script for undoing the deployment.">
</p>
<p align="center"><strong>Figure 2:</strong>Script for undoing the deployment.</p>




### Question 4: Create a GitHub Action to deploy the code changes in the Lambda function.
We created a CI/CD pipeline using Github Action with the following [lambda.yaml](.github/workflows/crud.yml) to automate deployment and running. This GitHub Action automatically deploys an AWS Lambda function whenever a new version tag (like v1.0.0) is pushed to the repository. It checks out the code, sets up Python 3.13, and configures AWS credentials using stored secrets. Then, it zips the Lambda function code and updates the function on AWS using the AWS CLI. After uploading the new code, it waits until the update is marked successful, and finally updates the function’s environment variables (like REGION and LOG_LEVEL). This ensures smooth, versioned deployments to the production environment.
<p align="center">
  <img src="img/crud/github_actions_lambda.png" alt="Github Action implemented.">
</p>
<p align="center"><strong>Figure 3:</strong>Github Action implemented.</p>

### Question 5: Share your thoughts about the above web application.


### Problems faced:

- **Running the deploy.sh:** While trying to run deploy.sh we faced and issue about permissions so we had to use following chmod script to give necessary permissions.
``` bash
 chmod +x deploy.sh 
```

- **Configuring deployment with Github Actions:** While testing our action workflow on github we faced an issue about updating code and environment variables of lambda right after each other. Since environment update were starting right after code updating aws was giving an error that is saying it is still doing an update. So our last job was failing (environment update) was failing because of that. We fixed the issue by updating our **yaml** file to make sure code update is finished before environment update.
``` yaml
    - name: Deploy to AWS
      run: |
          aws lambda update-function-code \
          --function-name ${{ secrets.LAMBDA_FUNCTION_NAME }} \
          --zip-file fileb://crud/lambda/lambda_crud.zip && \
              echo "Waiting for function update to complete..."
          while true; do
            status=$(aws lambda get-function-configuration \
            --function-name ${{ secrets.LAMBDA_FUNCTION_NAME }} \
            --query 'LastUpdateStatus' --output text)
          echo "Current update status: $status"
          [ "$status" = "Successful" ] && break
          [ "$status" = "Failed" ] && echo "Update failed." && exit 1
          sleep 2
          done
        
          aws lambda update-function-configuration \
          --function-name ${{ secrets.LAMBDA_FUNCTION_NAME }} \
          --environment "Variables={REGION=${{ secrets.REGION }},LOG_LEVEL=${{ secrets.LOG_LEVEL }}}"
```

### Screenshot of Milestones:

<p align="center">
  <img src="img/crud/executing_deployment_script_1.png" alt="Terminal output of the deploy.sh script, showing successful creation of the table and Lambda function.">
</p>
<p align="center"><strong>Figure 2:</strong> Running the deployment script – infrastructure created successfully.</p>

<p align="center">
  <img src="img/crud/curl_check_2.png" alt="Using curl command in the terminal to query the DynamoDB table and get a JSON response.">
</p>
<p align="center"><strong>Figure 3:</strong> Querying the API endpoint with curl – confirming data retrieval.</p>

<p align="center">
  <img src="img/crud/get_postman_3.png" alt="Testing the GET request with Postman. The response shows an empty 'Items' array indicating the table was initially empty.">
</p>
<p align="center"><strong>Figure 4:</strong> Testing the GET request with Postman – initial empty table response.</p>

<p align="center">
  <img src="img/crud/post_postman_4.png" alt="Sending a POST request via Postman to add an item ('milk') to the DynamoDB table. The response confirms the item was added successfully.">
</p>
<p align="center"><strong>Figure 5:</strong> POST request with Postman – item successfully added.</p>

<p align="center">
  <img src="img/crud/post_successful_5.png" alt="DynamoDB console view showing the 'milk' item successfully stored in the table.">
</p>
<p align="center"><strong>Figure 6:</strong> DynamoDB item view – 'milk' has been added.</p>

<p align="center">
  <img src="img/crud/working_app_6.png" alt="Browser view of the CRUD web app. Previously added items are listed, and a new item can be added via a form.">
</p>
<p align="center"><strong>Figure 7:</strong> Working CRUD web app in the browser.</p>

<p align="center">
  <img src="img/crud/logs_7.png" alt="AWS CloudWatch logs showing execution traces of the Lambda function with durations and memory usage.">
</p>
<p align="center"><strong>Figure 8:</strong> CloudWatch Lambda logs – successful invocations logged.</p>


## Task 8.2
In this task, we built a serverless web application that uses WebSockets to deliver real-time aircraft data to connected browsers. Instead of relying on constant polling, we used AWS API Gateway to establish persistent WebSocket connections, enabling two-way communication between clients and the server. Lambda functions handled connection events, stored client connection data in DynamoDB, and broadcast updates using data streamed from AWS Kinesis. The client-side, built with JavaScript and Leaflet.js, rendered a live map that updated dynamically as new aircraft data arrived.

### Task Summary

- Set up a WebSocket API using AWS API Gateway.
- Created Lambda functions for connection handling and messaging.
- Used DynamoDB to manage WebSocket connections.
- Streamed data using AWS Kinesis.
- Built a simple client with JavaScript and Leaflet.js.
- Automated deployment with a shell script.
- Tested real-time updates and synchronization across clients.
- Verified logs and environment variable changes in CloudWatch.

App

We managed all the AWS related operations using the shell script. After the deployments we got the architecture below:

- Clients (Web Browsers):
Multiple browser clients open a WebSocket connection to the backend using API Gateway. They can send and receive messages in real time.
- API Gateway (WebSocket API):
 Acts as the central hub that manages WebSocket connections. It routes incoming events to the appropriate Lambda functions based on the type of event:
- - connect: When a client connects
- - disconnect: When a client disconnects
- - default: When a message doesn't match a specific route
- Lambda Functions:
- - Connect Handler: Saves the client’s connection ID and metadata to DynamoDB.
- - Disconnect Handler: Removes the client’s connection ID from DynamoDB.
- - Default Handler: Responds to incoming messages  with configuration data.
- - Kinesis Handler: If there is an incoming data from Kinesis it triggers and returns it to the client or clients (if there are multiple connections).
- DynamoDB:
Stores active WebSocket connection IDs so that clients can later be identified and targeted when broadcasting updates.
- Kinesis:
A stream of aircraft data flows into AWS Kinesis. Kinesis Lambda function is triggered when new data arrives—it retrieves all active connections from DynamoDB and sends the data to each client via API Gateway.

Main foundation of this architecture is websockets which remains open and allows both way communication between lambda functions (serverless app) and client.
Build the above architecture was so easy with the help of [deployment script](websocket/deploy.sh). After script handled deploying all necessary parts (Lambda Functions, Dynamodb, API-Gateway etc.), we tested our application with the help of [sendFlights.py](websocket/sendFlights.py). Which is a python script that sends flight data retrieved with the (FlightApi24)[https://pypi.org/project/FlightRadarAPI ] to the AWS Kinesis, then Lambda function triggered and retrieve the data and pass it to the clients with open connections. After a successful test via our browser we checked how many log groups created in the AWS Cloudwatch. And we have seen different log group for each of the lambda functions:
- /aws/lambda/Kinesis
- /aws/lambda/WebSocket_connect
- /aws/lambda/WebSocket_default
- /aws/lambda/WebSocket_disconnect

<p align="center">
  <img src="img/websocket/log-groups.png" alt="Log groups in AWS">
</p>
<p align="center"><strong>Figure 9:</strong> Log groups in AWS</p>

### Questions
### Question 6: Go to one of the lambda functions and change the value of LOG_LEVEL from INFO to DEBUG in the "Configuration" tab "Environment variables" section. Do you need to redeploy the Lambda Function to have more details on the logs? Why?
When we update environment variables via the console and don't need to manually re-deploy the function to see the debug roles. We observed the debug logs right after we changed the environment variable in AWS Management Console. The reasons behind it:

- AWS automatically creates a new version of the Lambda function with the updated environment variables. 
- The change is applied immediately to the $LATEST version.

So that's wht there's no need for manual redeployment.

<p align="center">
  <img src="img/websocket/debug-on.png" alt="Debug logs after changing the environment variable">
</p>
<p align="center"><strong>Figure 10:</strong> Debug logs after changing the environment variable</p>

### Question 7: Create GitHub actions to deploy the code changes on the Lambda functions.
Below you can see our workflow file and the screenshot that is automating deployment of the application. We set our tag *websocket-v[0-9]+.[0-9]+.[0-9]+* like this to just trigger when we start tagging '*websocket*'. We did that to separate crud and websocket actions.
``` yaml
name: Deploy WebSocket App

on:
  push:
    tags:
      - 'websocket-v[0-9]+.[0-9]+.[0-9]+'

jobs:
  deploy:
    runs-on: ubuntu-latest

    env:
      API_KEY: ${{ secrets.API_KEY }}
      REGION: ${{ secrets.REGION }}
      CENTER: ${{ secrets.CENTER }}
      TOP_LEFT: ${{ secrets.TOP_LEFT }}
      BOTTOM_RIGHT: ${{ secrets.BOTTOM_RIGHT }}
      DYNAMO_TABLE: ${{ secrets.DYNAMO_TABLE }}
      LOG_LEVEL: ${{ secrets.LOG_LEVEL }}
      STREAM_NAME: ${{ secrets.STREAM_NAME }}
      ROLE: ${{ secrets.ROLE }}
      ACCOUNT_ID: ${{ secrets.ACCOUNT_ID }}
      LAMBDA_WEBSOCKET: WebSocket
      LAMBDA_KINESIS: Kinesis

    steps:
      - name: Checkout code
        uses: actions/checkout@v3

      - name: Set up AWS CLI
        uses: aws-actions/configure-aws-credentials@v1
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-session-token: ${{ secrets.AWS_SESSION_TOKEN }}
          aws-region: ${{ secrets.AWS_REGION }}

      - name: Install required tools
        run: sudo apt-get install -y jq zip uuid-runtime

      - name: Create Kinesis stream and DynamoDB table
        run: |
          set -e
          ENVIRONMENT_VARIABLES=()
          for var in API_KEY REGION CENTER TOP_LEFT BOTTOM_RIGHT DYNAMO_TABLE LOG_LEVEL; do
            ENVIRONMENT_VARIABLES+=($var=${!var})
          done
          ENVIRONMENT=$(IFS=, ; echo "${ENVIRONMENT_VARIABLES[*]}")
          echo "ENVIRONMENT: ${ENVIRONMENT}"

          aws kinesis create-stream \
              --stream-name ${STREAM_NAME} \
              --shard-count 1 || true

          STREAM_ARN=$(aws kinesis describe-stream \
              --stream-name ${STREAM_NAME} \
              | jq -r '.StreamDescription.StreamARN')
          echo "STREAM_ARN: ${STREAM_ARN}"

          aws dynamodb create-table \
            --table-name ${DYNAMO_TABLE} \
            --attribute-definitions AttributeName=connectionid,AttributeType=S \
            --key-schema AttributeName=connectionid,KeyType=HASH \
            --billing-mode PAY_PER_REQUEST \
            --region ${REGION} || true

      - name: Deploy Lambda for Kinesis
        run: |
          pushd websocket/lambda/kinesis
          zip lambda_kinesis.zip lambda_kinesis.py library_functions.py requirements.txt

          LAMBDA_ARN=$(aws lambda create-function \
            --function-name ${LAMBDA_KINESIS} \
            --zip-file fileb://lambda_kinesis.zip \
            --handler lambda_kinesis.lambda_handler \
            --runtime python3.13 \
            --role ${ROLE} \
            --environment "Variables={${ENVIRONMENT}}" \
            | jq -r '.FunctionArn')
          echo "LAMBDA_ARN: ${LAMBDA_ARN}"

          aws lambda create-event-source-mapping \
              --function-name ${LAMBDA_KINESIS} \
              --event-source  ${STREAM_ARN} \
              --batch-size 100 \
              --starting-position LATEST || true
          popd

      - name: Create WebSocket API
        run: |
          API_ID=$(aws apigatewayv2 create-api \
            --name "WebSocketAPI" \
            --protocol-type WEBSOCKET \
            --route-selection-expression "\$request.body.action" \
            | jq -r '.ApiId')
          echo "API_ID=${API_ID}" >> $GITHUB_ENV

      - name: Deploy WebSocket route Lambdas
        run: |
          pushd websocket/lambda/websocket
          for ROUTE in connect disconnect default; do
              echo "Deploying route: ${ROUTE}"

              zip lambda_websocket_${ROUTE}.zip lambda_${ROUTE}.py library_functions.py requirements.txt

              LAMBDA_ARN=$(aws lambda create-function \
                --function-name ${LAMBDA_WEBSOCKET}_${ROUTE} \
                --zip-file fileb://lambda_websocket_${ROUTE}.zip \
                --handler lambda_${ROUTE}.lambda_handler \
                --runtime python3.13 \
                --role ${ROLE} \
                --environment "Variables={${ENVIRONMENT}}" \
                | jq -r '.FunctionArn')
              echo "LAMBDA_ARN: ${LAMBDA_ARN}"

              STATEMENT_ID=$(uuidgen)
              aws lambda add-permission \
                --function-name ${LAMBDA_WEBSOCKET}_${ROUTE} \
                --principal apigateway.amazonaws.com \
                --statement-id "${STATEMENT_ID}" \
                --action lambda:InvokeFunction \
                --source-arn "arn:aws:execute-api:${REGION}:${ACCOUNT_ID}:${API_ID}/*/\$${ROUTE}"

              INTEGRATION_ID=$(aws apigatewayv2 create-integration \
                --api-id ${API_ID} \
                --integration-type AWS_PROXY \
                --integration-uri arn:aws:apigateway:${REGION}:lambda:path/2015-03-31/functions/${LAMBDA_ARN}/invocations \
                --integration-method POST \
                | jq -r '.IntegrationId')

              aws apigatewayv2 create-route \
                --api-id ${API_ID} \
                --route-key \$${ROUTE} \
                --target "integrations/${INTEGRATION_ID}"
          done
          popd

      - name: Deploy WebSocket API to production
        run: |
          STAGE="production"
          aws apigatewayv2 create-stage \
              --api-id ${API_ID} \
              --stage-name ${STAGE} \
              --no-auto-deploy || true

          aws apigatewayv2 create-deployment \
              --api-id ${API_ID} \
              --stage-name ${STAGE}

          URL="wss://${API_ID}.execute-api.${REGION}.amazonaws.com/${STAGE}/"
          echo "WebSocket URL: ${URL}"

          echo -e "{\"url\":\"${URL}\"}" > variables.json
          cat variables.json

```


<p align="center">
  <img src="img/websocket/github-websocket-action.png" alt="Github action for websocket app.">
</p>
<p align="center"><strong>Figure 11:</strong>Github action for websocket app.</p>

### Question 8: Assess the current version of the web application against each of the twelve factor application.
| Factor                 | Application Implementation                                                                  |
|------------------------|---------------------------------------------------------------------------------------------|
| 1. Codebase            | Single codebase stored in version control (e.g. Git), structured into Lambda functions.     |
| 2. Dependencies        | Dependencies defined in `requirements.txt` for each Lambda function.                        |
| 3. Config              | Configuration handled via `.env` file and passed as environment variables to Lambdas.       |
| 4. Backing Services    | Treats services like DynamoDB, Kinesis, and API Gateway as attached resources.              |
| 5. Build, Release, Run | All steps are combined in github action.                                                    |
| 6. Processes           | Stateless Lambda functions are invoked on demand, scaled independently.                     |
| 7. Port Binding        | Not applicable—API Gateway manages WebSocket ports and routes.                              |
| 8. Concurrency         | AWS services (Lambdas, API Gateway) scale automatically with concurrent users.              |
| 9. Disposability       | Lambdas start quickly, handle requests, and shut down—ideal for rapid scaling.              |
| 10. Dev/Prod Parity    | Same infrastructure and deployment script can be reused for dev and prod environments.      |
| 11. Logs               | Logging handled through CloudWatch for all Lambda functions.                                |
| 12. Admin Processes    | Maintenance tasks like testing or data injection handled via scripts like `sendFlights.py`. |

### Question 9: Provide screenshots of the significant Kinesis metrics shown in the "Monitoring" tab.
The Kinesis dashboard in the image displays real-time performance metrics for the flightRadar data stream. The top-left chart shows the total data throughput (GetRecords - sum) in MB/s, indicating low utilization well below the maximum limit. The top-right graph shows the Iterator Age in milliseconds, which represents how far behind the consumer is in reading the latest data—this value is decreasing, suggesting the system is catching up or processing data efficiently. The bottom-left chart displays GetRecords latency, showing a reduction in the average time it takes to retrieve records from the stream, which implies improved responsiveness. Lastly, the bottom-right chart shows the total number of records retrieved (GetRecords - sum) over time, with a steady decline that may indicate reduced data input or consumption. Overall, these metrics suggest that the application is efficiently consuming Kinesis data.

<p align="center">
  <img src="img/websocket/kinesis-metrics.png" alt="Kinesis metrics.">
</p>
<p align="center"><strong>Figure 12:</strong>Kinesis metrics.</p>

### Question 10: Provide screenshots of the DynamoDB table used, showing the different open connections.
We observed the open connections with their ids url and timestamps as it is seen in the below screenshot. These saved connections are used when lambda functions returns responses to the clients.
<p align="center">
  <img src="img/websocket/dynamodb-connection-ids.png" alt="Connection Ids in the dynamodb table.">
</p>
<p align="center"><strong>Figure 13:</strong>Connection Ids in the dynamodb table.</p>

### Question 11: Share your thoughts about the web application.
This is an example of a real-time web application built using serverless tools and WebSockets. Instead of asking the server for updates again and again (like polling), WebSockets keep a live connection open, so the server can send new data to the browser right away. This makes the app faster and more efficient. The system uses AWS services like Lambda, API Gateway, DynamoDB, and Kinesis, which means it can grow easily without needing any servers running all the time.

### Problems Faced:
- **Running [sendFlights.py](websocket/sendFlights.py):** While trying to run the  [sendFlights.py](websocket/sendFlights.py) it keeps gave the *ModuleNotFoundError: No module named 'FlightRadar24'* that is because there was another module named *flightradar24* and we were installing that one instead of the correct one *FlightRadarAPI*. So in order to solve this we cleared all the files of wrong package and install the correct one.
- **Role not being added:** While creating actions we forgot to add *ROLE* environment variable to github secrets that is why we got error in integration phase after adding that action worked smoothly.

### Screenshot of Milestones:

<p align="center">
  <img src="img/websocket/deployment-websocket-1.png" alt="Deployment log of DynamoDB and Kinesis.">
</p>
<p align="center"><strong>Figure 14:</strong> Deployment log showing environment setup and DynamoDB table creation.</p>


<p align="center">
  <img src="img/websocket/events-sent-2.png" alt="Console output of sent WebSocket events.">
</p>
<p align="center"><strong>Figure 15:</strong> Console output showing sent flight events.</p>


<p align="center">
  <img src="img/websocket/webapp-3.png" alt="Airport traffic shown on map.">
</p>
<p align="center"><strong>Figure 16:</strong> Real-time airport traffic visualized on a map using WebSocket data.</p>


### How long have you been working on this session? What have been the main difficulties that you have faced and how have you solved them? Add your answers to README.md.
It was a very solid lab session. Because of the deployment scripts we were able to set everything very smoothly. Since setting up the environment was easy we could put more focus on the architecture used in the lab. We truly learned how to use Lambda functions and create a serverless applications. We did not face too many problems everything was smooth. You can find the problems we faced in the following sections:
- [Problems faced task 8.1](#problems-faced)
- [Problems faced task 8.2](#problems-faced)

It took us around 3 days to complete the whole lab.

