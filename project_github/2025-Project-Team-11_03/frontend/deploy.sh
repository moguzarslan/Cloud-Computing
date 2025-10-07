#!/bin/bash

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${YELLOW}Starting frontend deployment process...${NC}"

# Check if AWS CLI is installed
if ! command -v aws &> /dev/null; then
    echo -e "${RED}AWS CLI is not installed. Please install it first.${NC}"
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo -e "${RED}Node.js is not installed. Please install it first.${NC}"
    exit 1
fi

# Install dependencies
echo -e "${YELLOW}Installing dependencies...${NC}"
npm install

# Build the application
echo -e "${YELLOW}Building the application...${NC}"
npm run build

# Create S3 bucket if it doesn't exist
BUCKET_NAME="travel-recommendations-frontend-$(date +%s)"
echo -e "${YELLOW}Creating S3 bucket: ${BUCKET_NAME}${NC}"
aws s3 mb s3://${BUCKET_NAME} --region us-east-1

# Disable block public access settings
echo -e "${YELLOW}Disabling block public access settings...${NC}"
aws s3api put-public-access-block \
    --bucket ${BUCKET_NAME} \
    --public-access-block-configuration "BlockPublicAcls=false,IgnorePublicAcls=false,BlockPublicPolicy=false,RestrictPublicBuckets=false"

# Configure S3 bucket for static website hosting
echo -e "${YELLOW}Configuring S3 bucket for static website hosting...${NC}"
aws s3api put-bucket-website \
    --bucket ${BUCKET_NAME} \
    --website-configuration '{
        "IndexDocument": {"Suffix": "index.html"},
        "ErrorDocument": {"Key": "index.html"}
    }'

# Create bucket policy for public access
echo -e "${YELLOW}Creating bucket policy...${NC}"
cat > bucket-policy.json << EOL
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "PublicReadGetObject",
            "Effect": "Allow",
            "Principal": "*",
            "Action": [
                "s3:GetObject"
            ],
            "Resource": [
                "arn:aws:s3:::${BUCKET_NAME}",
                "arn:aws:s3:::${BUCKET_NAME}/*"
            ]
        }
    ]
}
EOL

aws s3api put-bucket-policy \
    --bucket ${BUCKET_NAME} \
    --policy file://bucket-policy.json

# Upload files to S3
echo -e "${YELLOW}Uploading files to S3...${NC}"
aws s3 sync build/ s3://${BUCKET_NAME} --delete

# Get the S3 website URL
S3_WEBSITE_URL="http://${BUCKET_NAME}.s3-website-us-east-1.amazonaws.com"

# Update backend .env file with new frontend URL
echo -e "${YELLOW}Updating backend .env file...${NC}"
FRONTEND_URL="${S3_WEBSITE_URL}"
sed -i '' "s|FRONTEND_URL=.*|FRONTEND_URL=${FRONTEND_URL}|" ../backend/.env

# Create deployment info file
cat > deployment-info.txt << EOL
Deployment completed at: $(date)
Frontend URL: ${S3_WEBSITE_URL}
S3 Bucket: ${BUCKET_NAME}
Region: us-east-1
EOL

echo -e "${GREEN}Deployment completed successfully!${NC}"
echo -e "${GREEN}Frontend URL: ${S3_WEBSITE_URL}${NC}"
echo -e "${YELLOW}Note: The website is served over HTTP. For HTTPS, consider using CloudFront.${NC}"
echo -e "${GREEN}Deployment information saved to deployment-info.txt${NC}"

# Cleanup
rm -f bucket-policy.json 