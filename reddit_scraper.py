import requests
import pandas as pd

def get_reddit_trends_no_api(subreddit_name="IndianSkincareAddicts", limit=10):
    print(f"🕵️ Scanning Reddit: r/{subreddit_name} using the JSON bypass...")
    
    # The hidden JSON endpoint
    url = f"https://www.reddit.com/r/{subreddit_name}/hot.json?limit={limit}"
    
    # We have to disguise our code as a normal web browser so Reddit doesn't block it
    headers = {
        'User-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        print(f"❌ Blocked by Reddit. Status Code: {response.status_code}")
        return None
        
    data = response.json()
    
    # Extract the juicy data
    posts = []
    for child in data['data']['children']:
        post_data = child['data']
        # Skip pinned admin posts
        if not post_data['stickied']: 
            posts.append({
                'title': post_data['title'],
                'score': post_data['score'],
                'comments': post_data['num_comments']
            })
            
    df = pd.DataFrame(posts)
    return df

# Let's test it live!
if __name__ == "__main__":
    print("Initializing API-Free Reddit Scraper...\n")
    
    trending_posts = get_reddit_trends_no_api(subreddit_name="IndianSkincareAddicts", limit=10)
    
    if trending_posts is not None and not trending_posts.empty:
        print("✅ Successfully hacked into Reddit's JSON! Top discussions:\n")
        for index, row in trending_posts.iterrows():
            print(f"🔥 [{row['score']} upvotes | {row['comments']} comments]")
            print(f"   {row['title']}\n")