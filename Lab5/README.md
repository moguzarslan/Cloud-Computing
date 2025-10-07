# 2025-5-2

# CCBDA Lab-5 Report
In this lab, we build and deploy a signup web application using the Django framework, hosted via Docker, and integrated with cloud services such as AWS DynamoDB and AWS SNS. The goal is to create a working prototype that collects contact details of potential students interested in a new Cloud Computing course.

To ensure the application runs reliably across different environments, we containerize it using Docker, allowing us to encapsulate all dependencies and configurations into a single, portable unit. We begin with a development setup using a local virtual environment, then transition to Docker to build, run, and manage containers efficiently.

Later, we enhance the deployment using Docker Compose to orchestrate multi-container setups—specifically running the Django app alongside a PostgreSQL database. Finally, we apply best practices from the Twelve-Factor App methodology to make our app production-ready, scalable, and cloud-native.

## Task 5.1: Create a DynamoDB Table
We start with creating a DynamoDb Table using AWS learner lab. In this task we did not face any problem since it is a pretty short and easy task
## Task 5.2: Download the code for the Web App
Then we downloaded the source code of the web application from [repository](https://github.com/CCBDA-UPC/django-webapp). Since it was also easy and short task we did not face any problem.
## Task 5.3: Test the web app locally
In this part there were multiple steps:
- Configure AWS credentials in CLI and .env file
- Create a Python 3.13 virtual environment
- Install dependencies via requirements.txt
- Initialize Django DB and run the dev server
- Verify signup functionality and DynamoDB integration

In this part we learned many new things like how to use AWS CLI for configuring our credentials for our application also how to create virtual python environment for application specific needs.

After the implementation of each step we verified that our django application is working correctly with our DynamoDb. In the following part you can see the screen shots that verifies app is working correctly:
### Screenshots of Milestones

<p align="center">
  <img  src="img/first_record_form.png" alt="Web page accessed and form filled.">
</p>

<p align="center"><strong>Figure 1.1:</strong> Web page accessed and form filled.</p>
<p align="center">
  <img  src="img/first_record_submitted.png" alt="Form submitted successfully.">
</p>

<p align="center"><strong>Figure 1.2:</strong> Form submitted successfully.</p>
<p align="center">
  <img  src="img/email_saved.png" alt="Result on AWS DynamoDb">
</p>
<p align="center"><strong>Figure 1.3:</strong>Result on AWS DynamoDb</p>

### Problems Faced:
- **Python Version and Creating the Environment:** Our python version was below than the **3.13.2** which is used in the lab and our pip version was old too. So we faced error while trying to install [requirements.txt](https://github.com/CCBDA-UPC/2025-5-2/blob/main/django-webapp-main/requirements.txt) which is about not finding the required Django version (5.1.7). After upgrading our pytyon and pip versions we created new environment and was able to install requirements successfully.
- **Reaching the WebApp:** When we tried to reach the web app it gave the following error:

<p align="center">
  <img  src="img/problems-faced/error_allowed_hosts.png" alt="Not allowed host error.">
</p>
<p align="center"><strong>Figure 2:</strong>Not allowed host error.</p>

after checking the [settings.py](https://github.com/CCBDA-UPC/2025-5-2/blob/main/django-webapp-main/ccbda/settings.py) we have seen that allowed hosts are splitted with ':' but in the .env file it was splitted using ','. That is why we could not reach it with using localhost ip.


```
ALLOWED_HOSTS = os.getenv('DJANGO_ALLOWED_HOSTS').split(':')

```

```
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0

```

After changing the environment file we were able to reach the webapp successfully

## Task 5.4: Use AWS Simple Notification Service in your web app
In this task we followed these steps to integrate the webapp with AWS notification service:

- Create SNS Topic ccbda-signup-notifications with email subscription
- Update .env with NEW_SIGNUP_TOPIC
- Modify models.py and views.py to send notifications upon signup
- Verify SNS email notifications work

We did not face any problem during those steps. But it was impressive to see that variety of AWS services and how easy it is to integrate them to the application. 


### Screenshots of Milestones
<p align="center">
  <img  src="img/notification_subscription.png" alt="Notification topic subscription created.">
</p>
<p align="center"><strong>Figure 3.1:</strong>Notification topic subscription created.</p>

<p align="center">
  <img  src="img/message_sent.png" alt="Message sent verification from console.">
</p>
<p align="center"><strong>Figure 3.2:</strong>Message sent verification from console.</p>

<p align="center">
  <img  src="img/email_from_aws.png" alt="Received email from AWS.">
</p>
<p align="center"><strong>Figure 3.3:</strong>Received email from AWS.</p>

## Task 5.5: Configure Docker
We followed these steps:

- Write a basic Dockerfile for Django
- Build Docker image django-docker
- Run container and verify app works on http://0.0.0.0:8080

It was a short but an effective task. Because with dockerizing out application we improved on:
- Consistency across environments
- Speed up development and testing
- Simplify deployment
- Isolate environments

While running on container we used this command:
```
docker run -p 8080:8000 --env-file .env django docker
```
Whit this command we connected our local machine's 8080 port to our isolated docker container's 8000 port this is how our containerized django-app will communicate with outside. This means in order to reach our web app we need to used port 8080.

It is a very good and easy practice to learn how to work with docker. We additionally saw that Pycharm IDE has a very good integration with docker that eases the usage of docker.  

Although we faced some problems during the implementation, after completing the dockerization of our app we tested it and everything worked successfully.


### Screenshots of Milestones
<p align="center">
  <img  src="img/docker_large_image.png" alt="Docker image of the web app.">
</p>
<p align="center"><strong>Figure 4.1:</strong>Docker image of the web app.</p>

<p align="center">
  <img  src="img/docker_app_run.png" alt="Running the container.">
</p>
<p align="center"><strong>Figure 4.2:</strong>Running the container.</p>

### Problems Faced:
- **Connecting the Ports:** While running our container we used this command first:
```
docker run -p 8000:8080 --env-file .env django docker
```
so it was doing the opposite thing when connecting the ports. In this way our local machine's 8000 port connected to docker container's 8080 port. That is why we could not able to reach the application. After realizing that we fixed our command and able to reach the webapp successfully.

## Task 5.6: Deploy the target web app

## Task 5.7: Analysis of the twelve-factor app methodology
