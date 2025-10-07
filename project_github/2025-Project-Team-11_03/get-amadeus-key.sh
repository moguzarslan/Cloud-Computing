#!/bin/bash

# Load credentials from amadeus.env
if [ ! -f amadeus.env ]; then
  echo "Error: amadeus.env file not found!"
  exit 1
fi

# Export the variables in the env file
export $(grep -v '^#' amadeus.env | xargs)

# Check that both variables are set
if [ -z "$API_KEY" ] || [ -z "$API_SECRET" ]; then
  echo "Error: API_KEY or API_SECRET not set in amadeus.env"
  exit 1
fi

# Request access token
response=$(curl -s "https://test.api.amadeus.com/v1/security/oauth2/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=client_credentials&client_id=${API_KEY}&client_secret=${API_SECRET}")

# Extract token using jq (ensure jq is installed)
access_token=$(echo "$response" | jq -r '.access_token')

# Check if token was retrieved
if [ "$access_token" == "null" ] || [ -z "$access_token" ]; then
  echo "Error: Failed to retrieve access token. Response:"
  echo "$response"
  exit 1
fi

# Output token
echo "Access token:"
echo "$access_token"

