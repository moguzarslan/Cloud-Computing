# 2025-3-5
# Mehmet Oğuz Arslan CCBDA LAB-3 Report
## Task 3.1 - Lab1
**Lab summary:**
1. Exploring existing IAM Users and Groups
2. Reviewing IAM policies applied to pre-configured groups
3. Simulating a real-world scenario by assigning users to groups with specific permissions
4. Finding and utilizing the IAM sign-in URL
5. Testing policy impacts on service access

**Personal Opinion:** It was very practical lab to see how IAM policies works. It was my first experience in aws labs and I should say that it was really easy to follow. I learned how to create security policies and assign them to the users.

### Problems Faced:
- Only problem I faced was I could not see the EC2 instance when I logged in as user 2 and user 3. But I find a global search section to find instances and from there I was able to find and checked the appropirate results

### ScreenShots of Milestones:
<p align="center">
  <img src="lab1_img/can_see_instances_s3.png" alt="S3 access with user 1 (successful)">
</p>
<p align="center"><strong>Figure 1:</strong> S3 Read operation with user 1 (success).</p>

<br>

<p align="center">
  <img src="lab1_img/not_authorized_to_read_ec2.png" alt="EC2 access user 1 (not authorized)">
</p>
<p align="center"><strong>Figure 2:</strong> EC2 access user 1 (not authorized).</p>

<br>

<p align="center">
  <img src="lab1_img/not_authorized_s3.png" alt="S3 access user 2 (not authorized)">
</p>
<p align="center"><strong>Figure 3:</strong> S3 access user 2 (not authorized).</p>

<br>

<p align="center">
  <img src="lab1_img/check_instances_ec2.png" alt="EC2 access user 2 (successful)">
</p>
<p align="center"><strong>Figure 4:</strong> EC2 access user 2 (success).</p>

<br>

<p align="center">
  <img src="lab1_img/not_authorized_to_stop.png" alt="EC2 shutdown attempt user 2 (not authorized)">
</p>
<p align="center"><strong>Figure 5:</strong> EC2 shutdown attempt user 2 (not authorized).</p>

<br>

<p align="center">
  <img src="lab1_img/stop_success_ec2.png" alt="EC2 shutdown attempt user 3 (successful)">
</p>
<p align="center"><strong>Figure 6:</strong> EC2 shutdown attempt user 3 (successful).</p>

## Task 3.2 - Lab2
**Lab summary:**
1. Set up a Virtual Private Cloud (VPC).  
2. Create and configure subnets.  
3. Define security group rules.  
4. Deploy an EC2 instance within the VPC.

**Personal Opinion:** While trying to understand how is this system working, I make some researches about NAT and how is it work and what are the differences between NAT and Internet gateway. You can see the scheme created in the lab below:

<p align="center">
  <img src="lab2_img/lab2_scheme.png" alt="Lab2 final scheme">
</p>
<p align="center"><strong>Figure 7:</strong> Lab2 final scheme</p>

As you can see in the figure EC2 instance created on the additional subnet we created. For private networks NAT is used because they dont have a public ip. Unlikely in public subnets IGT is used directly because instances have public ip addresses. In the scheme we also have two different availability zone to increase general availability and prevent problems caused by system overloads and network failures.
### Problems Faced:
I have not faced any problem while doing the lab. But in order to understand the lab completely I had to do some additional research about NAT and IGT. Also about the availability zones because I couldn't understand why are they using the same ip range at first. 
### ScreenShots of Milestones:

<p align="center">
  <img src="lab2_img/vpc_working.png" alt="VPC running">
</p>
<p align="center"><strong>Figure 8:</strong> VPC running</p>

<p align="center">
  <img src="lab2_img/public_subnet_2_created.png" alt="Public subnet 2 created successfully">
</p>
<p align="center"><strong>Figure 9:</strong> Public subnet 2 created successfully</p>

<p align="center">
  <img src="lab2_img/private_subnet_2_created.png" alt="Private subnet 2 created successfully">
</p>
<p align="center"><strong>Figure 10:</strong> Private subnet 2 created successfully</p>

<p align="center">
  <img src="lab2_img/private_subnets_routed_NAT.png" alt="Private subnets routed to NAT successfully">
</p>
<p align="center"><strong>Figure 11:</strong> Private subnets routed to NAT successfully</p>

<p align="center">
  <img src="lab2_img/public_subnets_routed_IGT.png" alt="Public subnets routed to IGT successfully">
</p>
<p align="center"><strong>Figure 12:</strong> Public subnets routed to IGT successfully</p>

<p align="center">
  <img src="lab2_img/security_group_created.png" alt="Security group created successfully">
</p>
<p align="center"><strong>Figure 13:</strong> Security group created successfully</p>

<p align="center">
  <img src="lab2_img/ec2_started.png" alt="EC2 started on public subnet 2 successfully">
</p>
<p align="center"><strong>Figure 14:</strong> EC2 started on public subnet 2 successfully</p>

<p align="center">
  <img src="lab2_img/ec2_working.png" alt="EC2 running on public subnet 2 successfully">
</p>
<p align="center"><strong>Figure 15:</strong> EC2 running on public subnet 2 successfully</p>

<p align="center">
  <img src="lab2_img/final_result.png" alt="Reached to EC2 instance successfully">
</p>
<p align="center"><strong>Figure 16:</strong> Reached to EC2 instance successfully</p>

## Task 3.3 - Lab3
**Lab summary:**
1. Launch an EC2 web server with termination protection enabled.
2. Monitor the performance and status of your EC2 instance.
3. Update the security group settings to allow HTTP access to your web server.
4. Resize your EC2 instance for scalability and enable stop protection.
5. Investigate EC2 service limits and constraints.
6. Verify stop protection functionality by attempting to stop the instance.
7. Shut down your EC2 instance.

**Personal Opinion:** It was the longest lab session to follow. Also it was easier to understand than lab2, I didn't need to make some additional research to understand the concept. While doing this lab I also realized that Amazon did a great job to create very user-friendly interface to manage web services.

### Problems Faced:
I just faced one problem while doing the lab. It happened after I enabled HTTP access to web server, I was using Safari to access the web page but I couldn't. It was because Safari automatically search with "https://", when I cahange it manually to "http://" I was able to reach the webpage.
### ScreenShots of Milestones:

<p align="center">
  <img src="lab3_img/ec2_created.png" alt="EC2 instance created successfully">
</p>
<p align="center"><strong>Figure 17:</strong> EC2 instance created successfully</p>

<p align="center">
  <img src="lab3_img/ec2_running.png" alt="EC2 instance running">
</p>
<p align="center"><strong>Figure 18:</strong> EC2 instance running</p>

<p align="center">
  <img src="lab3_img/ec2_screenshot.jpg" alt="EC2 system log">
</p>
<p align="center"><strong>Figure 19:</strong> EC2 system log screenshot</p>

<p align="center">
  <img src="lab3_img/security_rule_http_added.png" alt="HTTP access rule added">
</p>
<p align="center"><strong>Figure 20:</strong> HTTP access rule added</p>

<p align="center">
  <img src="lab3_img/ec2_accessed.png" alt="EC2 instance accessed">
</p>
<p align="center"><strong>Figure 21:</strong> EC2 instance accessed</p>

<p align="center">
  <img src="lab3_img/ec2_instance_stoped.png" alt="EC2 instance stopped">
</p>
<p align="center"><strong>Figure 22:</strong> EC2 instance stopped</p>

<p align="center">
  <img src="lab3_img/ec2_instance_type_changed.png" alt="EC2 instance type changed">
</p>
<p align="center"><strong>Figure 23:</strong> EC2 instance type changed</p>

<p align="center">
  <img src="lab3_img/ec2_stop_protection_configured.png" alt="Stop protection configured">
</p>
<p align="center"><strong>Figure 24:</strong> Stop protection configured</p>

<p align="center">
  <img src="lab3_img/ec2_storage_8_to_10.png" alt="EC2 storage resized from 8GB to 10GB">
</p>
<p align="center"><strong>Figure 25:</strong> EC2 storage resized from 8GB to 10GB</p>

<p align="center">
  <img src="lab3_img/ec2_started_again.png" alt="EC2 instance started again">
</p>
<p align="center"><strong>Figure 26:</strong> EC2 instance started again</p>

<p align="center">
  <img src="lab3_img/ec2_can_not_be_stoped.png" alt="EC2 instance cannot be stopped due to stop protection">
</p>
<p align="center"><strong>Figure 27:</strong> EC2 instance cannot be stopped due to stop protection</p>

<p align="center">
  <img src="lab3_img/ec2_stoped_again.png" alt="EC2 instance stopped again after disabling stop protection">
</p>
<p align="center"><strong>Figure 28:</strong> EC2 instance stopped again after disabling stop protection</p>

## Task 3.4 Module 5 - Knowledge Check
In this AWS module, I learned the fundamentals of networking and how AWS services facilitate secure and scalable communication. I explored the basics of networking, including IP addressing and subnets, before diving into Amazon VPC, where I learned how to create and configure virtual private clouds with subnets, route tables, and gateways. Through a hands-on demonstration, I practiced using the VPC Wizard to set up networks efficiently. I also gained insights into VPC security, including security groups, network ACLs, and best practices for securing cloud environments. Additionally, I explored AWS Route 53, understanding how DNS works and how to manage domain resolution. CloudFront was another key topic, where I learned how content delivery networks improve website performance and security. Finally, I applied my knowledge in a hands-on lab by building a VPC and launching a web server, reinforcing the concepts in a practical setting. This module strengthened my understanding of AWS networking and content delivery, preparing me to design and manage cloud-based infrastructures effectively. Below you can find main achievements for each topic.

| **Topic**                | **What I Learned** |
|--------------------------|-------------------|
| **Networking Basics**    | Learned fundamental networking concepts, IP addressing, and subnets. |
| **Amazon VPC**          | Understood the purpose of VPCs and how to create and configure them in AWS. |
| **VPC Wizard**          | Practiced using AWS Console to set up VPCs, subnets, and route tables. |
| **VPC Networking**      | Explored how networking components like Internet Gateways and NAT Gateways work. |
| **VPC Security**        | Learned about security groups, network ACLs, and best practices for securing VPCs. |
| **Route 53**            | Understood AWS DNS service, how to manage domains, and configure DNS records. |
| **CloudFront**          | Learned how CloudFront distributes content globally for better performance and security. |


### ScreenShots of Milestones:
<p align="center">
  <img src="kc_img/module_5_kc.png" alt="Module 5 knowledge check finished.">
</p>
<p align="center"><strong>Figure 29:</strong> Module 5 knowledge check finished.</p>

## Task 3.5 - Activity - AWS Lambda
**Activity Summary:**
1. Create an AWS Lambda function.
2. Configure an Amazon EventBridge event to trigger the Lambda function every minute.
3. Set up an AWS Identity and Access Management (IAM) role with appropriate permissions.
4. Use the Lambda function to stop a running Amazon EC2 instance within your AWS account.

**Personal Opinion:** It was a short session that helps us learn one of the most important service, AWS Lambda. Implemented code in the session was a simple scheduled function but in order to understand fully I made some additional research and watch some videos about AWS Lambda. Turns out it can do much complex tasks. In my company we have dockerized applications, I found out that Lambda can also run containerized instances and scale them up or down automatically. This is a really useful service if you don't want to spend your time handling the infrastructure and just care about your application codes.

### Problems Faced:
Although it was a pretty simple lab session I faced some problem while deploying my code. Problem was not saving the file before the deployment and also there was a syntax error in my code because while pasting the code I did not fully replaced the old example code and there were a extra '}' left at the end. I turned back and look at my code again, after I realized ec2 instance is not stopped in 1 minute. Then fixed the syntax error, saved the file and deployed it correctly.  
### ScreenShots of Milestones:

<p align="center">
  <img src="activity_aws_lambda_img/lamda_function_created_1.png" alt="Lambda function created">
</p>
<p align="center"><strong>Figure 30:</strong> Lambda function created</p>

<p align="center">
  <img src="activity_aws_lambda_img/trigger_configured_2.png" alt="Trigger configured">
</p>
<p align="center"><strong>Figure 31:</strong> Trigger configured</p>

<p align="center">
  <img src="activity_aws_lambda_img/ec2_instance_found_3.png" alt="EC2 instance found">
</p>
<p align="center"><strong>Figure 32:</strong> EC2 instance found</p>

<p align="center">
  <img src="activity_aws_lambda_img/lamda_function_code_4.png" alt="Lambda function code">
</p>
<p align="center"><strong>Figure 33:</strong> Lambda function code</p>

<p align="center">
  <img src="activity_aws_lambda_img/code_deployed_5.png" alt="Code deployed">
</p>
<p align="center"><strong>Figure 34:</strong> Code deployed</p>

<p align="center">
  <img src="activity_aws_lambda_img/instance_stopped_6.png" alt="Instance stopped">
</p>
<p align="center"><strong>Figure 35:</strong> Instance stopped</p>

## Task 3.6 - Activity - AWS Elastic Beanstalk
**Activity Summary:**
1. Access a provided Amazon Web Services (AWS) account.
2. Work with a pre-created AWS Elastic Beanstalk environment.
3. Deploy code to the Elastic Beanstalk environment.
4. Observe AWS resources that compose the Elastic Beanstalk environment.

**Personal Opinion:** It was again a short session and easy to follow. After doing this session I wanted to compare Elastic Beanstalk and Lambda to understand better their capabilities.

| Feature        | AWS Elastic Beanstalk       | AWS Lambda        |
|---------------|---------------------------|-------------------|
| **Type**      | PaaS (Platform as a Service) | FaaS (Function as a Service) |
| **Use Case**  | Web apps, APIs, full-stack apps | Event-driven, short-lived tasks |
| **Scaling**   | Auto-scaling (EC2, Load Balancer) | Auto-scales per request |
| **Billing**   | Pay for EC2 & other resources | Pay per execution time & requests |
| **Startup Time** | Can be slow (EC2 provisioning) | Fast (runs on demand) |
| **Deployment** | Deploy & manage full apps | Deploy individual functions |
| **Statefulness** | Supports stateful applications | Stateless (external storage needed) |
| **Ideal For** | Long-running applications | Short, event-driven processes |

I made this comparison because since their capabilities are so wide and flexible sometimes it is hard to understand which is used for what. After the comparison I learned that AWS Lambda should be used for event driven applications on the other hand AWS Elastic Beanstalk should be used for long-run applications for example a web application that makes database queries. Beanstalk is also a good choice when you want to deploy your web application but don't want to spend time with infrastructure and load balancing operations.
### Problems Faced:
I faced a problem about macos and safari again. When I wanted to download **tomcat.zip** file that is given in the activity, system automatically unzipped file so I zipped it again and tried to deploy it. But I faced an error and directly thought it was because of the additional zip operation I made. So I changed my browser setting for not unzipping the files automatically and tried it again with the original zipped file, everything worked smoothly.
### ScreenShots of Milestones:

<p align="center">
  <img src="activity_elastic_beanstalk_img/eb_running_1.png" alt="Elastic Beanstalk environment running">
</p>
<p align="center"><strong>Figure 36:</strong> Elastic Beanstalk environment running</p>

<p align="center">
  <img src="activity_elastic_beanstalk_img/not_found_2.png" alt="Elastic Beanstalk application - 404 Not Found">
</p>
<p align="center"><strong>Figure 37:</strong> Elastic Beanstalk application - 404 Not Found</p>

<p align="center">
  <img src="activity_elastic_beanstalk_img/code_deployed_3.png" alt="New application version deployed">
</p>
<p align="center"><strong>Figure 38:</strong> New application version deployed</p>

<p align="center">
  <img src="activity_elastic_beanstalk_img/accessed_webapp_4.png" alt="Elastic Beanstalk application successfully accessed">
</p>
<p align="center"><strong>Figure 39:</strong> Elastic Beanstalk application successfully accessed</p>

<p align="center">
  <img src="activity_elastic_beanstalk_img/eb_monitoring_5.png" alt="Elastic Beanstalk monitoring dashboard">
</p>
<p align="center"><strong>Figure 40:</strong> Elastic Beanstalk monitoring dashboard</p>

<p align="center">
  <img src="activity_elastic_beanstalk_img/instances_ec2_6.png" alt="EC2 instances running for Elastic Beanstalk">
</p>
<p align="center"><strong>Figure 41:</strong> EC2 instances running for Elastic Beanstalk</p>

## Task 3.7 
### Module 8 Knowledge Check
In this module, I learned about different AWS database services and their use cases. I started with Amazon RDS, understanding how relational databases are managed in the cloud, followed by a hands-on console demonstration to set up and manage an RDS instance. Then, I explored Amazon DynamoDB, a NoSQL database service designed for high availability and scalability, and practiced working with it through another console demonstration. Next, I learned about Amazon Redshift, AWS’s data warehousing solution, and how it enables analytical processing of large datasets. I also explored Amazon Aurora, a relational database designed for high performance and availability. The hands-on lab session allowed me to build and configure a database server, reinforcing key concepts. You can find the table below that summarizes key takeaways for each topic:

| **Topic**                | **What I Learned** |
|--------------------------|-------------------|
| **Amazon RDS**          | Learned how AWS manages relational databases and how to set up an RDS instance. |
| **Console Demonstration - RDS** | Practiced using AWS Console to create and manage an RDS database. |
| **Lab - Build a Database Server** | Gained hands-on experience in setting up and configuring a database server. |
| **Amazon DynamoDB**      | Understood NoSQL databases, their scalability, and how DynamoDB handles workloads. |
| **Console Demonstration - DynamoDB** | Practiced working with DynamoDB using the AWS Console. |
| **Amazon Redshift**      | Learned about AWS’s data warehousing solution and how it supports analytics. |
| **Amazon Aurora**        | Explored how Amazon Aurora offers high performance and availability for relational databases. |
| **Wrap-Up & Knowledge Check** | Reviewed and tested my understanding of AWS-managed database services. |

### ScreenShots of Milestones:
<p align="center">
  <img src="kc_img/module_8_kc.png" alt="Module 8 knowledge check finished.">
</p>
<p align="center"><strong>Figure 42:</strong> Module 8 knowledge check finished.</p>

### Module 8 Lab5 
**Lab Summary:**
1. Set up and launch a highly available Amazon RDS database instance.  
2. Configure the database to allow connections from your web server.  
3. Deploy a web application and interact with the database.

**Personal Opinion:**
It was the longest lab for me because of the mistake I made which is explained in the [problems faced](#problems-faced-5) section. But overall it was a good lab that show how to create our database and integrate it to our VPC. You can find the final architecture diagram below:

<p align="center">
  <img src="lab5_img/lab_5_diagram.png" alt="Implemented diagram of Lab 5">
</p>
<p align="center"><strong>Figure 43:</strong> Implemented diagram of Lab 5</p>

This diagram illustrates a high-availability Amazon RDS database setup across multiple Availability Zones (AZs) for fault tolerance and disaster recovery. The primary RDS DB instance (master) is hosted in Private Subnet 1 (AZ A), while a replica (secondary) is in Private Subnet 2 (AZ B), ensuring automatic failover in case of failure. Both instances are secured by RDS-specific security groups that control database access. The web server, deployed in a public subnet, communicates with the database, while an Internet Gateway allows public connectivity for the web layer. A NAT Gateway in the public subnet enables secure outbound internet access for private resources, such as the RDS instances, without exposing them directly. This architecture provides scalability, security, and resilience, ensuring continuous database availability even in case of AZ failures.
### Problems faced:
In this Lab I made two mistakes listed below:
1. **Selecting wrong db type:** I made my first mistake in the database creation part. Instead of MYSQL I choose Aurora(MYSQL compatible) option while selecting the engine option. That's why configuration sections were different than the ones described in the lab. When I realized the difference I turned back and found out my mistake.

<p align="center">
  <img src="lab5_img/lab5_mistake.png" alt="Choosing wrong db engine">
</p>
<p align="center"><strong>Figure 44:</strong> Choosing wrong db engine</p>

2. **Hitting Load test tab before submitting the db config:** In the web server I accidentally clicked Load Test tab which increased the CPU usage to %100 so I could not submit the db configuration. I had to redo the lab from the start.

### ScreenShots of Milestones:

<p align="center">
  <img src="lab5_img/security_group_creaed_1.png" alt="Database security group created">
</p>
<p align="center"><strong>Figure 45:</strong> Database security group created</p>

<p align="center">
  <img src="lab5_img/db_subnet_group_created_2.png" alt="Database subnet group created">
</p>
<p align="center"><strong>Figure 46:</strong> Database subnet group created</p>

<p align="center">
  <img src="lab5_img/db_created_3.png" alt="Database instance created">
</p>
<p align="center"><strong>Figure 47:</strong> Database instance created</p>

<p align="center">
  <img src="lab5_img/web_server_4.png" alt="Web server accessing database">
</p>
<p align="center"><strong>Figure 48:</strong> Web server accessing database</p>

<p align="center">
  <img src="lab5_img/submit_result_5.png" alt="Database connection form submission">
</p>
<p align="center"><strong>Figure 49:</strong> Database connection form submission</p>

<p align="center">
  <img src="lab5_img/data_update_test_6.png" alt="Data update test in database">
</p>
<p align="center"><strong>Figure 50:</strong> Data update test in database</p>


## Task 3.8 - Module 9 Knowledge Check
In this module, I learned about the core principles of designing a well-architected cloud infrastructure using AWS. The module introduced the AWS Well-Architected Framework, covering best practices for building secure, high-performing, and cost-efficient cloud systems. I explored operational excellence, focusing on automation, monitoring, and continuous improvement of cloud operations. The security section emphasized protecting data, managing permissions, and implementing encryption. I also learned about reliability, including how to design systems that can recover from failures and scale effectively. The performance efficiency section covered selecting appropriate resources and optimizing workloads for better efficiency. Additionally, I explored cost optimization strategies to manage expenses while maintaining performance. The module also introduced AWS Trusted Advisor, a tool that provides real-time recommendations for improving security, performance, and cost efficiency. 

**Summary Table:**

| **Topic**                | **What I Learned** |
|--------------------------|-------------------|
| **AWS Well-Architected Framework** | Learned key principles for designing secure, efficient, and cost-effective cloud architectures. |
| **Operational Excellence** | Explored automation, monitoring, and continuous improvement for cloud operations. |
| **Security** | Understood best practices for data protection, access control, and encryption in AWS. |
| **Reliability** | Learned how to design fault-tolerant systems that can recover from failures. |
| **Performance Efficiency** | Explored resource optimization, scaling strategies, and workload efficiency. |
| **Cost Optimization** | Learned strategies to minimize cloud expenses while maintaining performance. |
| **AWS Trusted Advisor** | Understood how to use AWS Trusted Advisor for security, performance, and cost recommendations. |
| **Knowledge Check** | Tested my understanding of AWS cloud architecture best practices. |

<p align="center">
  <img src="kc_img/module_9_kc.png" alt="Module 9 knowledge check finished.">
</p>
<p align="center"><strong>Figure 51:</strong> Module 9 knowledge check finished.</p>


## Task 3.9 
In this module, I learned how AWS enables scalable and resilient architectures through auto-scaling and monitoring services. I started with Elastic Load Balancing (ELB), which distributes incoming traffic across multiple instances to improve availability and reliability. Then, I explored Amazon CloudWatch, a monitoring service that collects and analyzes logs, metrics, and alarms to provide real-time insights into AWS resources and applications. The next section introduced Amazon EC2 Auto Scaling, which automatically adjusts computing resources based on demand to maintain application performance while optimizing costs. 

### Module 10 Knowledge Check

**Summary Table:**

| **Topic**                     | **What I Learned** |
|--------------------------------|-------------------|
| **Elastic Load Balancing (ELB)** | Learned how ELB distributes traffic to improve availability and fault tolerance. |
| **Amazon CloudWatch**          | Understood how to monitor AWS resources using logs, metrics, and alarms. |
| **Amazon EC2 Auto Scaling**    | Explored how auto-scaling dynamically adjusts computing resources based on demand. |
| **Hands-on Lab**               | Practiced setting up auto-scaling and load balancing for scalability and resilience. |
| **Knowledge Check**            | Reviewed and tested my understanding of AWS auto-scaling and monitoring concepts. |

<p align="center">
  <img src="kc_img/module_10_kc.png" alt="Module 10 knowledge check finished.">
</p>
<p align="center"><strong>Figure 52:</strong> Module 10 knowledge check finished.</p>

### Module 10 Lab-6

**Lab Summary:**
1. **Create an Amazon Machine Image (AMI)** from a running instance.  
2. **Create a Load Balancer** to distribute traffic across instances.  
3. **Create a Launch Template** and configure an **Auto Scaling Group**.  
4. **Automatically Scale New Instances** based on demand.  
5. **Create Amazon CloudWatch Alarms** and **monitor performance** of your infrastructure.

**Personal Opinion:**
It was a long lab session but also easy to follow. At the end of the lab sawing new instances because of the cpu follow helped me understood the whole lab session completely. Result of this lab was the architecture diagram below:

<p align="center">
  <img src="lab6_img/implemented_diagram.png" alt="Implemented Diagram Lab 6">
</p>
<p align="center"><strong>Figure 53:</strong> Implemented Diagram Lab 6</p>


This diagram represents a **highly available and scalable AWS architecture** utilizing **Auto Scaling, load balancing, and database redundancy** across multiple **Availability Zones (AZs)**. The infrastructure is deployed within a **VPC (10.0.0.0/16)** and includes both **public and private subnets**. A **public subnet** in each AZ provides internet connectivity, with a **NAT Gateway** enabling secure outbound access for private instances. The **Application Load Balancer (ALB)**, placed in a public subnet, distributes incoming traffic across multiple **web instances** hosted in private subnets, which are part of an **Auto Scaling Group** for dynamic resource management. The **RDS database** is configured with a **primary instance in AZ A** and a **secondary (replica) instance in AZ B** for **fault tolerance and high availability**. Security groups are applied to **web instances, the ALB, and RDS instances**, ensuring controlled access and communication. This setup enhances **resilience, scalability, and security**, making it an efficient architecture for **web applications with a relational database backend**.

### Problems faced:
I did not faced a particular problem but I had some difficulties during the session. One of them was about misplaced instruction in lab overview. In Lab overview task 28 ***Enable group metrics collection within CloudWatch*** was misplaced, It should have been on task 30 (step 4). The other one was I had to wait more than 5 minutes for alarms to triggering probably it was about safari not reloading the web-server page when page is not in view or may be it took a little bit more time to overload the server.

### ScreenShots of Milestones:
<p align="center">
  <img src="lab6_img/AMI_created_1.png" alt="AMI created from instance">
</p>
<p align="center"><strong>Figure 54:</strong> AMI created from instance</p>

<p align="center">
  <img src="lab6_img/target_group_created_2.png" alt="Target group created for load balancer">
</p>
<p align="center"><strong>Figure 55:</strong> Target group created for load balancer</p>

<p align="center">
  <img src="lab6_img/load_balancer_created_3.png" alt="Load balancer successfully created">
</p>
<p align="center"><strong>Figure 56:</strong> Load balancer successfully created</p>

<p align="center">
  <img src="lab6_img/launch_template_created_4.png" alt="Launch template created">
</p>
<p align="center"><strong>Figure 57:</strong> Launch template created</p>

<p align="center">
  <img src="lab6_img/autoscaling_group_created_5.png" alt="Auto Scaling group created">
</p>
<p align="center"><strong>Figure 58:</strong> Auto Scaling group created</p>

<p align="center">
  <img src="lab6_img/instances_checked_6.png" alt="EC2 instances checked">
</p>
<p align="center"><strong>Figure 59:</strong> EC2 instances checked</p>

<p align="center">
  <img src="lab6_img/web_app_opened_7.png" alt="Web application accessed via load balancer">
</p>
<p align="center"><strong>Figure 60:</strong> Web application accessed via load balancer</p>

<p align="center">
  <img src="lab6_img/in_alarm_8.png" alt="CloudWatch alarm triggered for high CPU utilization">
</p>
<p align="center"><strong>Figure 61:</strong> CloudWatch alarm triggered for high CPU utilization</p>

<p align="center">
  <img src="lab6_img/additional_instances_launched_9.png" alt="Additional instances launched by Auto Scaling">
</p>
<p align="center"><strong>Figure 62:</strong> Additional instances launched by Auto Scaling</p>

<p align="center">
  <img src="lab6_img/web_server_terminated_10.png" alt="Web server instance terminated">
</p>
<p align="center"><strong>Figure 63:</strong> Web server instance terminated</p>

## Conclusion
### Q310 How long have you been working on this session?
I worked for this session about 1 week and 1 day.
### Q311 How long have you been working on this session?
Each difficulty or problem I faced for each task can be found in their correspondent *"Problems faced"* section.You can used following links to reach them:

- [Task 3.1 Problems faced](#problems-faced)
- [Task 3.2 Problems faced](#problems-faced-1)
- [Task 3.3 Problems faced](#problems-faced-2)
- [Task 3.5 Problems faced](#problems-faced-3)
- [Task 3.6 Problems faced](#problems-faced-4)
- [Task 3.7 Problems faced](#problems-faced-5)
- [Task 3.9 Problems faced](#problems-faced-6)

As a general overview of problems, they mainly were about:
- Minor personal mistakes I made while following the lab (Ex. [Task 3.7 Problems faced](#problems-faced-5) )
- Mistakes in lab overview (Ex. [Task 3.9 Problems faced](#problems-faced-6) )
- Mistakes about OS, browser type etc. (Ex. [Task 3.3 Problems faced](#problems-faced-2), [Task 3.6 Problems faced](#problems-faced-4) )

Although I faced some problems, they were not hard and most of them took maximum couple of minutes to solve. Overall, lab sessions and tasks were easy to follow and helped a lot to learn in a practical point of view.