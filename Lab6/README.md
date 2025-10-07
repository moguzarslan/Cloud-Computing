# 2025-6-4
# CCBDA Lab 06 
## Task 6.1
### Task Summary
- Create a PostgreSQL database on AWS RDS using **Easy Create**
- Make the RDS instance **publicly accessible**
- Update **security group**
  - Add **inbound rule** to allow PostgreSQL (port 5432) from your IP

- Copy the **Endpoint DNS** of the database
- Use **PyCharm** to test connection with:

- Build Docker image for Django app
  ```bash
  docker build -t django-docker:v1.0.0 .
### Questions
##### QS612: Using the above configuration file, what steps will you follow to have the web application running in your local Docker use the AWS RDS database engine?
No, you should not keep that access open on a production system. Allowing public access exposes the database to potential security risks, including unauthorized access and attacks. In production, database access should be restricted to trusted IPs or internal networks using private VPCs, VPNs, or bastion hosts. This ensures better control, security, and compliance with best practices and regulations.

##### QS613: Explain what does the code in the box above. How can you execute it inside the Docker container?
**What it does:**

* Creates a new PostgreSQL database named ccbdadb.
* Creates a new user ccbdauser with password ccbdapassword and grants permissions (createdb, createrole, bypassrls).
* Sets the default timezone for the user to UTC.
* Changes the ownership of the ccbdadb database to ccbdauser.

**How to execute it:**
1. Copy the SQL commands into a file named init_db.sql.
2. Enter the Docker container running the Django app:
  ```
docker exec -it <container_id_of_django_app> bash
```  
```
psql --host=$DB_HOST --port=$DB_PORT --username=postgres < init_db.sql
```  
##### QS614: What is the result of "SELECT * FROM django_migrations
So to retrieve this we used following command inside the docker container:
```
$ psql -h $DB_HOST -p $DB_PORT -U postgres -d $DB_NAME
```
and after connecting the database we simply execute the query, below you can see the result.
<p align="center">
  <img src="img/query_tested_3.png" alt="Result of the query.">
</p>
<p align="center"><strong>Figure 1:</strong>Result of the query.</p>

### Problems faced:
Major problems faced during the lab were the followings:

- **Connection to AWS postgres:** We first try to connect the database with following command:
```
$ psql -U postgres -d ccbdadb
```
Without setting the host using the environment variables. We fixed the issue by correcting our script.

### Screenshot of Milestones:
<p align="center">
  <img src="img/database_created_1.png" alt="Database created.">
</p>
<p align="center"><strong>Figure 2:</strong>Database created.</p>

<p align="center">
  <img src="img/database_accessed_2.png" alt="Database accessed via Pycharm.">
</p>
<p align="center"><strong>Figure 3:</strong>Database accessed via Pycharm.</p>

## Task 6.2
### Task Summary
- Discover your **AWS Account ID** using AWS CLI:

- Login to AWS ECR

- Create a **Docker repository** in AWS ECR:

- Tag the **Docker image** for ECR:

- **Push the image** to AWS ECR:

### Problems faced:
It was a pretty straightforward task and we did not face any major problem.
### Screenshot of Milestones:

<p align="center">
  <img src="img/ecr_login_4.png" alt="Login to AWS ECR via Docker succeeded.">
</p>
<p align="center"><strong>Figure 4:</strong> Login to AWS ECR via Docker succeeded.</p>

<p align="center">
  <img src="img/ecr_repo_created_5.png" alt="AWS ECR Repository created.">
</p>
<p align="center"><strong>Figure 5:</strong> AWS ECR Repository created.</p>

<p align="center">
  <img src="img/docker_image_tagged_6.png" alt="Docker image tagged.">
</p>
<p align="center"><strong>Figure 6:</strong> Docker image tagged.</p>

<p align="center">
  <img src="img/docker_image_pushed_7.png" alt="Docker image pushed to ECR.">
</p>
<p align="center"><strong>Figure 7:</strong> Docker image pushed to ECR. </p>

## Task 6.3
It was the longest and hardest task in the lab session. We faced more problems then we faced in other sessions. But overall it was very helpful to understand how Elastic Beanstalk work with out containerized application.

### Task Summary

- Identify **current EC2 instance** information using instance metadata:

- Add EC2 internal IP to Django `ALLOWED_HOSTS` dynamically in `settings.py`:

- **Initialize Elastic Beanstalk environment**:

- Create the Elastic Beanstalk environment.

- Create deployment command with custom script

- Create **Dockerrun.aws.json**

- Launch Beanstalk app:

- Confirm deployment and app URL

### Questions

##### QS631: What have you found in the zip file? Why do you think it is like that?
The zip file from S3 contains the source code of the Dockerrun.aws.json file. It is probably becau
```json
{
  "AWSEBDockerrunVersion": "1",
  "Image": {
    "Name": "135533628045.dkr.ecr.us-east-1.amazonaws.com/django-webapp-docker-repo:v1.0.0"
  },
  "Ports": [
    {
      "ContainerPort": 8000
    }
  ]
}
```
<p align="center">
  <img src="img/django_s3_zips_12.png" alt="Zip files in S3 bucket.">
</p>
<p align="center"><strong>Figure 8:</strong> Zip files in S3 Bucket.</p>

After examining the logs of Eb while starting we found out that it is uploading the json to S3 bucket while creating the environment:
```
Uploading django-webapp-eb/app-250408_162441179529.zip to S3. This may take a while.
```
It is because AWS Elastic Beanstalk can access it during environment creation or updates. This file serves as a blueprint that tells Elastic Beanstalk which Docker image to pull from ECR, which container port to expose, and how to run the app and it is stored in S3 Bucket.

##### QS632: How many EC2 and ELB instances are running? Thoughts?
We observed just one  EC2 instance running it is because of the configuration we made:
```
'min-instances': '1',
'max-instances': '3',
```
Since there is not a huge load on the app Elastic Beanstalk keep the instance number minimum and just run one instance.
##### QS633: What happens if one EC2 instance is terminated?
When we stopped the only instance, we get a gateway timeout error while trying to access the app.
<p align="center">
  <img src="img/ec2StopTest/ec2_stopped.png" alt="Ec2 instance stopped.">
</p>
<p align="center"><strong>Figure 9:</strong> Ec2 instance stopped.</p>
<p align="center">
  <img src="img/ec2StopTest/gateway_error.png" alt="Gateway timeout error.">
</p>
<p align="center"><strong>Figure 10:</strong> Gateway timeout error.</p>

##### QS634: What happens after 3 minutes? Why?
Beanstalk automatically started another instance to recover and when the launching finished, we could reach the app again successfully.

<p align="center">
  <img src="img/ec2StopTest/ec2_stopped.png" alt="Another ec2 instance started by Eb.">
</p>
<p align="center"><strong>Figure 11:</strong> Another ec2 instance started by Eb.</p>

### Problems faced

- **Macos build Docker Image:**: We build our docker image with the regular command ``` docker build -t django-docker:v1.0.0 .  ``` but when we tried to launch it in Linux environment via Elastic Beanstalk it gave error (``` stdout: , stderr: exec /usr/local/bin/gunicorn: exec format error ```) and environment could not be created. We found this error in the logs that we retrieve with ```eb logs``` command. After our research we understood that it is compatability issue between macos builded image and linux environment. And we solved it using following command to build our container ```docker buildx build --platform linux/amd64 -t django-docker:v1.0.0 . --load```
- **Late update of settings.py**:To be able to fix severe status of our environment we created inbound rule for our app to reach postgre database. After that we saw that we still have the error. Then we figured out we did not make the necessary update to settings.py that is announced in Raco. We updated the Debug variable in settings.py with the following ```DEBUG = os.environ.get("DJANGO_DEBUG", default='False') == 'True'```

### Screenshot of Milestones

<p align="center">
  <img src="img/launched_eb_9.png" alt="Elastic Beanstalk launched.">
</p>
<p align="center"><strong>Figure 12:</strong> Elastic Beanstalk launched.</p>

<p align="center">
  <img src="img/severe_status_10.png" alt="Eb Environment status is severe.">
</p>
<p align="center"><strong>Figure 2:</strong>Eb Environment status is severe.</p>

<p align="center">
  <img src="img/app_success_11.png" alt="App working successfully after the fixes.">
</p>
<p align="center"><strong>Figure 13:</strong> App working successfully after the fixes.</p>

<p align="center">
  <img src="img/eb_terminated_13.png" alt="Eb terminated successfully.">
</p>
<p align="center"><strong>Figure 14:</strong> Eb terminated successfully.</p>




## Task 6.4
It was pretty short task but also confusing. Because at first we did not understand fully what rollover means and how it works. But at the end we figured out the whole log architecture and implemented the task.

### Task Summary
- Enhanced **log management** using Django’s logging configuration system.
- Added two custom log **formatters**: `verbose` (with EC2 instance ID, module, file, line) and `simple`.
- Introduced three log **handlers**:
  - `console`: for administrative and development logs
  - `file`: local rotated file logs
  - `s3`: a custom handler to push rotated logs to an AWS S3 bucket
- Inserted the logging configuration in `settings.py`:

- Defined custom S3 handler `S3RotatingFileHandler` in `ccbda/__init__.py`:

- Added these environment variables to env file and `settings.py`:
  ```env
  AWS_S3_BUCKET_NAME=team99.ccbda.upc.edu
  AWS_S3_LOGS_PREFIX=logs/
  ```

### Questions

##### QS641: What issues have you met when following the above instructions?
Only issue was we did not understand how rollover works correctly, so we were surprised when we did not see the log files in s3 bucket after we launched the app. But after we understood how it works we created logs to reach max bytes size (5 KB) to trigger the rollover and see the logs in s3.
##### QS643: Run the web application locally and play with the log size of the s3 handler and see how the bucket keeps receiving log files. Share your thoughts.
- By reducing the `maxBytes` to a very smaller value (2 KB), we were able to trigger rollover quickly and saw file size in the s3 bucket was actually 2 KB.
- This confirmed that **log rotation and offloading to S3** work effectively and allow centralized access for debugging and analysis.

### Problems faced

- **S3 Rollover:** As it mentioned in [QS641](#qs643-run-the-web-application-locally-and-play-with-the-log-size-of-the-s3-handler-and-see-how-the-bucket-keeps-receiving-log-files-share-your-thoughts) we did not understand how rollover mechanism worked and expected to see the logs in the s3 bucket immediately after app launched. Then we understood how mechanism works and create logs till 5 KB then we observed the log file in the bucket successfully.

### Screenshot of Milestones
<p align="center">
  <img src="img/logging/logs_stored.png" alt="Stored logs in the S3 bucket.">
</p>
<p align="center"><strong>Figure 15:</strong> Stored logs in the S3 bucket.</p>

<p align="center">
  <img src="img/logging/example_logs.png" alt="Example logs in new log format containing instance id.">
</p>
<p align="center"><strong>Figure 16:</strong> Example logs in new log format containing instance id.</p>

<p align="center">
  <img src="img/logging/max_bytes_changed.png" alt="New log file in bucket after maxBytes changed.">
</p>
<p align="center"><strong>Figure 17:</strong> New log file in bucket after maxBytes changed.</p>

## Task 6.5
It was not a very long task but we faced many errors. They were easy to solve and we solved them quickly because we tested the app locally before push it to the AWS.
## Task 6.5
### Task Summary
- Added a **new search route** to the Django app to list and filter leads.

- Updated `form/urls.py`.

- Created the **controller** in `form/views.py`.

- The view supports two optional GET parameters:
  - `preview`: Filters leads based on preview interest (`Yes` or `No`)
  - `domain`: Filters emails by domain (`@domain.com`)

- Implemented the `get_leads` method in `form/models.py`.

- Created `form/templates/search.html` to display filtered leads or domains.

- Updated the **menu bar** in `form/templates/generic.html` to add a link to search.

- Verified functionality locally and online.
### Questions
##### Q51: Has everything gone alright? What have you changed?
When we were testing the app locally we commented getmetadata() function and parts related to it in settings.py. Because these would not work since it is not running inside ec2 server so they were failing the application on launch when we were testing the application. So after the tests and verifying the app works successfully in local we uncommented the parts related to getmetaData() in setting.py and push the updated image with updated version number to the cloud.
After we started our Elastic Beanstalk with updated docker image we tested the new functionality and everything worked smoothly.
##### Q52: Explain all the steps that you have followed after changing the web application code to have the web application updates running in the cloud.
1. **Test** all changes locally on `127.0.0.1:8080`
2. Uncomment the parts related to getmetaData() in setting.py
3. Rebuild the docker image with new version number
4. Push it to the AWS
5. Update the **Dockerrun.aws.json** with name image version
6. Restart our Elastic Beanstalk environment with updated image
   ```bash
   docker build -t django-docker:v1.0.2 .
   docker tag django-docker:v1.0.1 <registry-id>.dkr.ecr.us-east-1.amazonaws.com/django-webapp-docker-repo:v1.0.2
   docker push <registry-id>.dkr.ecr.us-east-1.amazonaws.com/django-webapp-docker-repo:v1.0.2
   ```

##### Q53: Draw a diagram of the current deployment of the web app using a tool such as Draw.io
<p align="center">
  <img src="img/architecture_diagram.png" alt="Diagram of the Architecture">
</p>
<p align="center"><strong>Figure 1:</strong> Diagram of  the Architecture</p>

##### Q54: Assess the current version of the web application against each of the twelve factor application.
Assessment against twelve-factor methodology.
1. Codebase: One codebase tracked in revision control, many deploys.
This version of the web application is compliant with this factor. The application has a single, centralized codebase tracked with version control (Git), supporting multiple environments like local development and cloud deployment. There is no duplication of the codebase.
2. Dependencies: Explicitly declare and isolate dependencies.
This version of the web application is compliant with this factor. Dependencies are explicitly declared using tools like pip and a requirements.txt file. Packages such as Django and boto3 are managed clearly, ensuring repeatability and proper dependency isolation.
3. Config: Store config in the environment.
This version of the web application is partially compliant with this factor. Some configurations are sourced via os.getenv(), but others are still hardcoded in settings.py. To fully comply, all environment-specific values (AWS keys, bucket names, table names) should come from environment variables, using .env file during local development and environment configuration on the EC2 instance in production.
4. Backing Services: Treat backing services as attached resources.
This version of the web application is compliant with this factor. External services like AWS S3 and DynamoDB are treated as attachable resources, accessed using boto3. This allows services to be swapped without code changes, which aligns with the principle.
5. Build, Release, Run: Strictly separate build and run stages.
This version of the web application is partially compliant with this factor. The application doesn’t explicitly separate build, release, and run stages. Ideally, this would include a build phase (installing dependencies), a release phase (setting environment configs), and a run phase (starting the server). There is also no set/defined Docker or CI/CD pipelines to enforce this separation.
6. Processes: Execute the app as one or more stateless processes.
This version of the web application is compliant with this factor. The application runs as a stateless service. All state is stored in external services (DynamoDB, S3), and requests are independent. This enables the app to scale and restart without issues.
7. Port Binding: Export services via port binding.
This version of the web application is compliant with this factor. The app serves HTTP traffic by binding to a port, which Django supports out-of-the-box.
8. Concurrency: Scale out via the process model.
This version of the web application is partially compliant with this factor. While Django supports concurrency, there is no mention of a WSGI/ASGI server like Gunicorn with multiple workers. To scale effectively, multiple worker processes or threads should be configured.
9. Disposability: Fast startup and graceful shutdown.
This version of the web  application is partially compliant with this factor. Startup behaviour is fast, but there’s no mention of graceful shutdown handling. Ideally, services like DB or S3 clients should be closed cleanly, and the app should start and stop quickly for better resiliency.
10. Dev/Prod Parity: Keep development, staging, and production as similar as possible.
This version of the web application is partially compliant with this factor. There are differences between development and production environments.
11. Logs: Treat logs as event streams.
This version of the web application is compliant with this factor. Logging is treated as an important aspect of the application. Logs are structured with metadata, written to file, and uploaded to AWS S3. This makes logs central and disposable, allowing external tools to process them later.
12. Admin Processes: Run admin/management tasks as one-off processes.
This version of the web application is partially compliant with this factor. While Django supports management commands, there's no indication of custom one-off admin tasks being used. Adding  these kinds of commands and running them through manage.py or temporary containers would help in this area.

| Factor              | Compliance                                     |
|---------------------|------------------------------------------------|
| Codebase            | Single codebase, Git tracked                   |
| Dependencies        | Managed via `requirements.txt`                 |
| Config              | Managed via environment variables              |
| Backing services    | RDS, DynamoDB, S3 configured as services       |
| Build, release, run | Docker and Elastic Beanstalk handle separation |
| Processes           | Stateless, horizontally scalable               |
| Port binding        | Django binds to 8000 in Docker container       |
| Concurrency         | Managed via Beanstalk autoscaling              |
| Disposability       | Short startup/shutdown, restart-friendly       |
| Dev/prod parity     | Docker ensures consistent environments         |
| Logs                | Streamed to S3, console, and file              |
| Admin processes     | Management commands via Docker exec            |

### Problems Faced
There were a lot of minor mistakes:
- **Typo in get_leads() function:** In the given code for the function get_leads() we had to do the following change
```
#OLD CODE
dynamodb = boto3.resource('dynamodb',
                                  region_name=AWS_REGION,
                                  aws_access_key_id=AWS_ACCESS_KEY_ID,
                                  aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
                                  aws_session_token=AWS_SESSION_TOKEN)
```
```
#NEW CODE
 dynamodb = boto3.resource('dynamodb',
                                      region_name=settings.AWS_REGION,
                                      aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
                                      aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
                                      aws_session_token=settings.AWS_SESSION_TOKEN)
```
- **Typo in views.py:** There was a typo in views.py that was resulting the app not finding the search.html. After we corrected it everything worked smoothly.
```
#OLD CODE
 if domain or preview:
        #MISTAKE search.html
        return render(request, 'search.html', {'items': items})
    else:
        domain_count = Counter()
        domain_count.update([item['email'].split('@')[1] for item in items])
        #MISTAKE search.html
        return render(request, 'search.html', {'domains': sorted(domain_count.items())})
```
```
#NEW CODE
 if domain or preview:
        #Changed to forms/search.html
        return render(request, 'form/search.html', {'items': items})
    else:
        domain_count = Counter()
        domain_count.update([item['email'].split('@')[1] for item in items])
        #Changed to forms/search.html
        return render(request, 'form/search.html', {'domains': sorted(domain_count.items())})
```
### Screenshot of Milestones
<p align="center">
  <img src="img/search_emails_15.png" alt="Searching screen.">
</p>
<p align="center"><strong>Figure 1:</strong> Searching screen.</p>

<p align="center">
  <img src="img/find_emails_16.png" alt="Search result on local app.">
</p>
<p align="center"><strong>Figure 2:</strong>Search result on local app.</p>

<p align="center">
  <img src="img/result_online_17.png" alt="Search result on cloud deployed app.">
</p>
<p align="center"><strong>Figure 3:</strong> Search result on cloud deployed app.</p>

### Q55: How long have you been working on this session? What have been the main difficulties that you have faced and how have you solved them?
**Total time:** Around 1 week

It was a very long lab session and we faced a lot of problems that are defined in each section. They were mainly about OS differences and typos in the code:

- [Problems Faced Task 6.1](#problems-faced)
- [Problems Faced Task 6.2](#problems-faced-1)
- [Problems Faced Task 6.3](#problems-faced-2)
- [Problems Faced Task 6.4](#problems-faced-3)
- [Problems Faced Task 6.5](#problems-faced-4)


These were resolved by checking AWS documentation, testing queries in isolation, and refining conditions in `get_leads`.
