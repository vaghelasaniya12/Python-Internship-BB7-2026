
import requests

def get_post_details(post_id):

    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    response = requests.get(url)

    if response.status_code == 200:
        post = response.json()
        return post

    else:
        print("Failed to fetch post")
        return None


result = get_post_details(12)

print(result)
