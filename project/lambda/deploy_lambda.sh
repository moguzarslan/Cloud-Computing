#!/bin/bash

set -e

# === Load lambda.env config ===
source $1

# Escape CITY_IATA_CODES

# Build key="value" pairs safely
ENVIRONMENT_VARIABLES=()
for var in TICKETMASTER_API_KEY AMADEUS_API_KEY AMADEUS_API_SECRET REGION DEPARTURE_CITIES DYNAMODB_TABLE; do
  ENVIRONMENT_VARIABLES+=("${var}=\"${!var}\"")
done

# Manually append the escaped CITY_IATA_CODES
ENVIRONMENT_VARIABLES+=("CITY_IATA_CODES='${CITY_IATA_CODES}'")

# Join variables with comma
ENVIRONMENT=$(IFS=, ; echo "${ENVIRONMENT_VARIABLES[*]}")
# === Clean up ===
rm -f $ZIP_FILE

rm -rf venv
rm -f $ZIP_FILE

# Set up virtualenv
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
deactivate

# Package site-packages (dependencies)
cd venv/lib/python3.13/site-packages
zip -r9 ../../../../$ZIP_FILE . > /dev/null
cd ../../../../

zip -g $ZIP_FILE recommendation_builder.py > /dev/null


# === Deploy or update Lambda ===
echo "📦 Deploying Lambda: $LAMBDA_NAME"

if aws lambda get-function --function-name $LAMBDA_NAME --region $REGION >/dev/null 2>&1; then
  echo "🔁 Updating existing Lambda function..."
  aws lambda update-function-code \
    --function-name $LAMBDA_NAME \
    --zip-file fileb://$ZIP_FILE \
    --region $REGION
else
  echo "🆕 Creating new Lambda function..."
    zip $ZIP_FILE recommendation_builder.py requirements.txt
    LAMBDA_ARN=`aws lambda create-function \
    --function-name TravelRecommendationUpdater \
    --zip-file fileb://$ZIP_FILE \
    --handler recommendation_builder.lambda_handler \
    --runtime python3.13 \
    --timeout 600 \
    --role ${ROLE} \
    --environment "Variables={${ENVIRONMENT}}" \
    | jq -r '.FunctionArn'`
    echo "LAMBDA_ARN: ${LAMBDA_ARN}"
fi

# === Create or update EventBridge rule ===
echo "📅 Creating or updating daily trigger: $RULE_NAME"

aws events put-rule \
  --name $RULE_NAME \
  --schedule-expression "$SCHEDULE" \
  --region $REGION

# === Allow EventBridge to invoke Lambda ===
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)

aws lambda add-permission \
  --function-name $LAMBDA_NAME \
  --statement-id "AllowExecutionFromEventBridge" \
  --action "lambda:InvokeFunction" \
  --principal events.amazonaws.com \
  --source-arn arn:aws:events:$REGION:$ACCOUNT_ID:rule/$RULE_NAME \
  --region $REGION \
  || echo "ℹ️ Permission already exists"

# === Add Lambda as EventBridge target ===
aws events put-targets \
  --rule $RULE_NAME \
  --targets "Id"="1","Arn"="arn:aws:lambda:$REGION:$ACCOUNT_ID:function:$LAMBDA_NAME" \
  --region $REGION

echo "✅ Deployment complete. Lambda will run daily at scheduled time: $SCHEDULE"


echo "🚀 Invoking Lambda immediately for initial run..."
aws lambda invoke \
  --function-name $LAMBDA_NAME \
  --invocation-type Event \
  --region $REGION \
  --payload '{}' \
  response.json > /dev/null

echo "✅ Lambda invoked successfully. Next run scheduled by EventBridge."