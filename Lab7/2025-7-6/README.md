# Lab 7: CI/CD


## Introduction

In the previous section, we designed and created a cloud architecture to handle
the production side of a web application:

![Architecture](images/01-starting-architecture.png)

However, we explained that this architecture is not enough to handle the
development side of a web application. In this lab, we will create a CI/CD
pipeline to handle the development side of a web application.

## Previous Steps

Before we start, we need to make sure that we properly set up the entire 
environment we had in the previous lab. This includes:
- A **DynamoDB Table** to store sign-ups
- An **RDS Instance** for Django's management and metadata
- An **SNS Topic** for sign-up notifications
- An **S3 Bucket** for the logs of the web servers
- An **ECR Repository** to store the built images
- An **Elastic Beanstalk environment and application** for the web servers

To do this in a repeatable manner, we created two new scripts:
- [`createServices.py`](.housekeeping/scripts/createServices.py): This script 
  prompts the user for some general information about the services and, in
  parallel, spawns all the services¹.
- [`deployElasticBeanstalk.sh`](.housekeeping/scripts/deployElasticBeanstalk.sh):
  This script handles the packaging and deployment of the application to the
  already created Elastic Beanstalk environment.

> ¹ The Learner Lab account provided does not allow us to create RDS instances
> programmatically. Therefore, we need to create the RDS instance manually.

On top of those two, we used the scripts and CLI tools provided in the previous
lab to create the rest of the services.

### From zero to production

Here's a quick step-by-step guide to set up the entire environment from scratch:

1. Prepare an environment file (`.env`) with the following properties:
    ```bash
    AWS_REGION="us-east-1"
    AWS_ACCESS_KEY_ID="YOUR_AWS_ACCESS_KEY_ID"
    AWS_SECRET_ACCESS_KEY="YOUR_AWS_SECRET_ACCESS_KEY"
    AWS_SESSION_TOKEN="YOUR_AWS_SESSION_TOKEN"

    DJANGO_DEBUG="False"
    DJANGO_ALLOWED_HOSTS="0.0.0.0:127.0.0.1:localhost"
    DJANGO_SECRET_KEY="-lm+)b44uap8!0-^1w9&2zokys(47)8u698=dy0mb&6@4ee-hh"
    DJANGO_LOGLEVEL="INFO"
    ```
2. In the AWS console, create an RDS instance with the following properties:
    - Engine: PostgreSQL
    - Version: 14.9
    - DB instance class: db.t3.micro
    - Storage type: General Purpose (SSD) (gp3)
    - Allocated storage: 20 GiB
    - Publicly accessible: Yes
3. While the RDS instance is being created, run the following command to create
   the rest of the services:
    ```bash
    python3 .housekeeping/scripts/createServices.py
    ```
    Note that this script will prompt you for some of the RDS information, which
    you should provide exactly as you created it in the AWS console.
    This script will provide you with some contents that you should add to the
    `.env` file, as well as the contents of the `Dockerrun.aws.json` file. Make
    sure to add them to the files before proceeding. Remember to run `python3
    manage.py migrate` to create the tables. You may need to temporarily allow
    public access to the RDS instance to do this (Remember: both in the Security
    Group's Inbound Rules, and in the RDS configuration's Public Access toggle).
4. Navigate to `.housekeeping` and run the following command to initialize the
    Elastic Beanstalk environment:
    ```bash
    eb init -p docker --region us-east-1
    ```
    If you have trouble with the authentication, make sure that you have updated
    the AWS credentials in `~/.aws/credentials`, `~/.aws/config`, and the
    environment variables in the `.env` file.
5. Inside the `.housekeeping` directory, run the following command:
    ```bash
    python3 scripts/ebcreate.py path/to/.env YOUR_EB_ENV_NAME
    ```
    and then copy and run the command that it provides you with to create the
    Elastic Beanstalk environment. It should start with `eb create ...`.
    Note that the first time that you execute this, it should fail, because we
    haven't still published anything to the ECR repository.
6. Once the environment has been created, navigate to the created RDS instance's
    inbound rules and add the security group of the Elastic Beanstalk
    environment to the inbound rules (Protocol: PostgreSQL). This will allow the
    web servers to communicate with the database.

To publish changes to the web page, execute the following script:
```bash
python3 .housekeeping/scripts/deployElasticBeanstalk.py <VERSION_TAG>
```

Following these examples, we were able to have the web page up and running in
no time.

![Page Working](images/02-page-working.png)

## Continuous Delivery

The first step towards a proper CI/CD pipeline is to handle delivery 
automatically. Delivery consists on automating the process of building,
testing and deploying the application. In this lab, we will use GitHub Actions
to automatically trigger the build and deployment process when a commit is
tagged with a version number (`vM.m.p`, where `M` is referred to as the 'Major'
version, `m` as the 'minor', and `p` as the 'patch').

Once we had the workflow configured, and the GitHub secrets set up, we tested it
by changing the color of the page header to red, and then tagging the commit 
with `v1.0.1`. This triggered the workflow, as can be seen in the *Actions* page
in the GitHub repository.

![Action Running](images/03-action-running.png)

The action built the image, pushed it to the ECR repository, and deployed it to
the Elastic Beanstalk environment. The resulting page was red, as expected.

![Page Red](images/04-page-red.png)

> [!IMPORTANT]
> The variables `ELASTIC_BEANSTALK_APP_NAME` and `ELASTIC_BEANSTALK_ENV_NAME`
> from the GitHub secrets are the names of the Elastic Beanstalk application and
> environment, respectively, which can be found in the 
> `.housekeeping/.elasticbeanstalk/config.yml` file.

If we take a look at the logs being generated by the newly deployed version,
we can see that it generates a lot more logs than the previous versions.

![Logs](images/05-new-logs.png)

We'll take a look at some systems for centrally managing these logs, as well as
extracting some useful information from them, in the next section.

### About the deployment process

Note that the strategy used for the deployment is a rolling deployment. This
means that the new version of the application is deployed to a subset of the
instances in the environment, and then gradually to the rest of the instances.
If at any point the deployment fails, the process is rolled back to the previous
version. This is a good strategy to minimize downtime and ensure that the
application is always available. However, because we are using a single
instance, this means that the application will be unavailable during the
deployment process. This is not a problem for us, as we are using this
environment for testing purposes. However, in a production environment, we
would recommend using a blue-green deployment strategy, which consists of
deploying the new version of the application to a new environment, and then
switching the traffic to the new environment once the deployment is complete.
This way, the application is always available, and the deployment process is
much safer.

### About the GitHub Secrets

In the lab statement, a script is provided to update the GitHub secrets
automatically, as well as manage the `Dockerrun.aws.json` file. This script 
reads the aws credentials, as well as some additional configuration from the 
environment, and then it uses the `GitHub API` to upload these as encrypted
secrets on the repository.

Additionally, it generates an updated `Dockerrun.aws.json` file by using a 
template. However, as we created our own `deployElasticBeanstalk.py` script, we
decided to ignore this part of the script.

This is an example of a script that could help us streamline the process of
setting up settings and deployments.