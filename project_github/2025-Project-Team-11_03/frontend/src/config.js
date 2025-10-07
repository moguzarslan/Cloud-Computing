const config = {
  apiUrl: process.env.REACT_APP_API_URL || '\t\n' + 'https://em5o2xqejj.execute-api.us-east-1.amazonaws.com/production/',
  environment: process.env.NODE_ENV || 'development'
};

export default config; 