"""
Guided Project Exploring Hacker News Posts

In this project, we'll work with a dataset of submissions to popular technology site Hacker News.

Hacker News is a site started by the startup incubator Y Combinator, where user-submitted stories (known as "posts") receive votes and comments, similar to reddit. Hacker News is extremely popular in technology and startup circles, and posts that make it to the top of the Hacker News listings can get hundreds of thousands of visitors as a result.
"""

# Import the file
from csv import reader
opened_file = open("hacker_news.csv", encoding='utf-8')
readed_file = reader(opened_file)
hn = list(readed_file)
print(hn[:5])

# Removing Headers from a list of lists 
headers = hn[0]
hn = hn[1:]
print(headers)
print(hn[:5])

# Extracting ask_hn and show_hn posts:
ask_posts = []
show_posts = []
other_posts = []

for post in hn:
    title = post[1]
    if title.lower().startswith("ask hn"):
        ask_posts.append(post)
    elif title.lower().startswith("show hn"):
        show_posts.append(post)
    else:
        other_posts.append(post)

print(len(ask_posts)) 
print(len(show_posts))
print(len(other_posts))

# Calculating the Average Number of Comments for Ask_HN and Show_HN Posts:

total_ask_comments = 0

for post in ask_posts:
    total_ask_comments += int(post[4])
    
avg_ask_comments = total_ask_comments / len(ask_posts)
print(avg_ask_comments)

total_show_comments = 0


for post in show_posts:
    total_show_comments += int(post[4])
    
avg_ask_comments = total_show_comments / len(show_posts)
print(avg_ask_comments)

# Ask posts, are more likely to receive more comments them show posts

# Finding the number of ask_posts and comments by hour created:

import datetime as dt

result_list = []

for post in ask_posts:
    result_list.append(
        [post[6], int(post[4])]
    )
         
counts_by_hour = {}
comments_by_hour = {}
date_format = "%m/%d/%Y %H:%M"


for each_row in result_list:
    date = each_row[0]
    comment = each_row[1]
    time = dt.datetime.strptime(date, date_format).strftime("%H")
    if time in counts_by_hour:
        comments_by_hour[time] += comment
        counts_by_hour[time] += 1
    else:
        comments_by_hour[time] = comment
        counts_by_hour[time] = 1

comments_by_hour

# Calculating the Average Number of Comments for Asc_HN Posts by Hour

avg_by_hour = []

for hr in comments_by_hour:
    avg_by_hour.append([hr, comments_by_hour[hr] / counts_by_hour[hr]])

avg_by_hour

# Sorting and Printing Values from List of Lists.
# Identify the hours with the highest values.

swap_avg_by_hour = []

for row in avg_by_hour:
    swap_avg_by_hour.append([row[1], row[0]])

print(swap_avg_by_hour)

sorted_swap = sorted(swap_avg_by_hour, reverse=True)

sorted_swap

print("Top 5 Hours for 'Ask HN' Comments")
for avg, hr in sorted_swap[:5]:
    print(
        f"{dt.datetime.strptime(hr, '%H').strftime('%H:%M')}: {avg:.2f} average comments per post")