# CyberWalNet Social Media Agent

import feedparser
import openai
import tweepy
from instabot import Bot
from linkedin_api import Linkedin

# Set up credentials for APIs
TWITTER_API_KEY = 'your_twitter_api_key'
TWITTER_API_SECRET = 'your_twitter_api_secret'
TWITTER_ACCESS_TOKEN = 'your_twitter_access_token'
TWITTER_ACCESS_TOKEN_SECRET = 'your_twitter_access_token_secret'

LINKEDIN_USERNAME = 'your_linkedin_username'
LINKEDIN_PASSWORD = 'your_linkedin_password'

# RSS feed URL
RSS_FEED_URL = 'https://example.com/feed'

# Initialize API clients
# Twitter
auth = tweepy.OAuth1UserHandler(TWITTER_API_KEY, TWITTER_API_SECRET, TWITTER_ACCESS_TOKEN, TWITTER_ACCESS_TOKEN_SECRET)
twitter_api = tweepy.API(auth)

# Instagram
instagram_bot = Bot()

# LinkedIn
linkedin_api = Linkedin(LINKEDIN_USERNAME, LINKEDIN_PASSWORD)

def fetch_rss_feeds(url):
    feeds = feedparser.parse(url)
    return feeds['items']

def generate_post_content(feed_item):
    prompt = f"Generate a social media post for the following news article: {feed_item.title} - {feed_item.link}"
    response = openai.ChatCompletion.create(
        model='gpt-3.5-turbo',
        messages=[{'role': 'user', 'content': prompt}]
    )
    return response['choices'][0]['message']['content']

def post_to_twitter(content):
    twitter_api.update_status(content)

def post_to_instagram(content):
    instagram_bot.login(username='your_instagram_username', password='your_instagram_password')
    instagram_bot.upload_photo('path_to_image.jpg', caption=content)

def post_to_linkedin(content):
    linkedin_api.submit_share(content)

if __name__ == '__main__':
    feeds = fetch_rss_feeds(RSS_FEED_URL)
    for item in feeds:
        post_content = generate_post_content(item)
        post_to_twitter(post_content)
        post_to_instagram(post_content)
        post_to_linkedin(post_content)