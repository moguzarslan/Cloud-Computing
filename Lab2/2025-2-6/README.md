# 2025-2-6
## Q211 Output of WordCountTensorFlow_1
Screenshot of the output of the *WordCountTensorFlow_1.py* program, which computes and prints the 10 most common words in the book. 
A line has been added to the code to print the total number of words in the book.

![Word count 1 output](img/word_count_1.png)


## Q212 Output of WordCountTensorFlow_2
![Word count 2 output](img/word_count_2.png)
<br>
Screenshot of the output of the WordCountTensorFlow_2.py program, which computes and prints the 10 most common words in the book. 
It is interesting to see that total number of words increased with the punctuation removal.
### Why the number of words for WordCountTensorFlow_2 is higher than the number of words for WordCountTensorFlow_1?
Tokenization is defined as the process of dividing a text into smaller units, called *tokens*, while possibly removing certain characters, such as punctuation. *Tokens* can be words, numbers, symbols, *n-grams*, or individual characters.  

One of the requirements of this task was to remove punctuation. When we remove punctuation (*"'!"#$%&'()*+,-./:;<=>?@[]^_`{|}~'*), words that were previously considered a single *token* may be split into multiple distinct *tokens*.  

For example, the word *"open-source"*, which is also present in the text file, is split into two separate *tokens*, *"open"* and *"source"*, after the removal of punctuation.  

**Before →** *"open-source"* (1 *token*)  
**After →** *"open"*, *"source"* (2 *tokens*)

## Q213a Why no Tensorflow?
Tensorflow is not in the most common words list because of the stop words. "of","to","in","a","is","that","and","we" are the stop words that are most common in file since they don't have a real meaning they are actually blocking our way to find most common meaningful words.

## Q213b Output of WordCountTensorFlow_3
![Word count 3 output](img/word_count_3.png)
<br>
It is seen that with the removal of stop words we can see now the word 'Tensorflow' and also other more meaningful words.

## Q221 Is the data printed correctly?
Yes everything printed correctly as you can see in the screenshots below.
It was very interesting to explore the following aspects during the execution of this task:  

- **Becoming familiar with the BlueSky API** and the AT Protocol.  
- **Managing credentials securely** using *dotenv*.  
- **Using a Python client to interact with BlueSky**, performing operations such as posting and engaging with posts.  
- **Implementing an automated workflow** that includes login, posting, and interacting with posts.

![Post Bluesky](img/Arslan_post.png)
![Post Bluesky](img/Egidati_post.png)

## Q22 Retrieving the posts
After obtaining the *BlueSky_2.py* code and adding the *login_to_client* module for authentication, we attempted to retrieve 100 posts from *upc.edu*.
Everything worked smoothly, except for a small initial issue caused by a mismatch between the web login credentials and the credentials required for *atproto* (ATP_EMAIL, ATP_PASSWORD).  
Below, you can see screenshots of excerpts from the 100 posts.
<br>
![Retrieve posts Bluesky start](img/posts_start.png)
![Retrieve posts Bluesky middle](img/posts_middle.png)
![Retrieve posts Bluesky last](img/posts_last.png)

## Q23: Posts pre-processing
The task involves preprocessing BlueSky posts to improve text tokenization. The code uses a regular expression (regex) approach to accurately recognize and segment various typical elements of social media posts, such as:

- **Mentions** (@user)  
- **Hashtags** (#topic)  
- **URLs**  
- **Emoticons**  
- **Words with apostrophes or hyphens**  
- **Numbers and other special characters**
  
We implement the code for pre-processing and try it for two handlers. One of them is "upc.edu" as you can see the examples below:
<br>
![pre-pro1](img/pre-processing-1.png)
![pre-pro2](img/pre-processing-2.png)
![pre-pro3](img/pre-processing-3.png)
<br>
The other one is "stanfordpress.bsky.social" with the examples below:
<br>
![pre-pro-en1](img/pre-processing-en-1.png)
![pre-pro-en2](img/pre-processing-en-2.png)
![pre-pro-en3](img/pre-processing-en-3.png)
## Q24: How long have you been working on this session? What have been the main difficulties you have faced and how have you solved them?
We have been working on this session for 3 hours approximately. These are the problems we faced:
1. We have seen that when we remove the punctuations total word number was increased. That seemed us like a problem first but then we understood the real reason behind and add it [here](#why-the-number-of-words-for-wordCounttensorFlow_2-is-higher-than-the-number-of-words-for-wordcounttensorflow_1).
2. One of us forget to pull before making changes in his local repository. So we could not push the update. To solve the issue we made --hard push to overwrite the latest commit. Then we just implement the changes in the last commit again (Last commit was a small change about readme file so thats why we choosed to overwrite it and do it again).
3. During the execution of the program to publish the first post on my BlueSky account, issues arose because the account's email and password did not match the environment variables of the AT Proto Client (ATP_EMAIL and ATP_PASSWORD). The problem was later resolved by properly aligning the credentials, allowing the post to be published in the feed.
4. We were also get confused about the [last exercise](#q23-posts-pre-processing) because there was a mention about "tweepy" in lab explanation repo. So we confused about using the architecture we implement for Bluesky or re-implement the whole structure for twitter. But in the end we thought using Bluesky implementation would be the right choice.
We then used a portion of the code from the *BlueSky_2.py* file to obtain a total of 10 posts. Subsequently, the pre-processing function was applied to each of the posts.

## AWS course impression
## LEO
The AWS course modules for this week are particularly interesting and highly technical, unlike those from the first week. However, they are quite complex for two main reasons: on the one hand, the use of highly specialized language; on the other, the lack of a solid prior foundation on many of the topics covered. The practical labs are particularly valuable, as they provide detailed, step-by-step explanations that allow for hands-on application of the acquired knowledge, thus facilitating comprehension.  
Moreover, I do not find the lab demonstration videos particularly useful, as the step-by-step guide is already very clear and comprehensive.
## OGUZ
First parts of the AWS course modules was hard to follow. Because they were just high overview for AWS but there were no practical approach to actually learn the systems by heart. With this week's modules I started to have more fun because of the detailed technical explanations and practical approaches. For me best way to learn something is having some practices, so I believe that labs in the AWS course will help me to learn in a better and easier way. 
