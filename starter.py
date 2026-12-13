"""
Exercise: Build Your API Testing Toolkit (Python portion)
Module 4 — REST API Fundamentals
Lesson 10 — Practice Exercise
Estimated time: 40 minutes

Objective: Build a reusable API client class following the base class + subclass pattern.
"""

import requests


# ============================================================
# Implement the APIClient base class
# It should:
# - Accept base_url and optional default_headers in __init__
# - Use requests.Session() for connection reuse
# - Have get(), post(), patch(), delete() methods
# - Each method should prepend base_url to the path
# - Each method should call response.raise_for_status()
# ============================================================
class APIClient:
    """Base class for API clients. Extend this for each specific API."""

    def __init__(self, base_url: str, default_headers: dict = None):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update(default_headers or {})

    def _url(self, path: str) -> str:
        """Combine base_url with a path."""
        return f"{self.base_url}/{path.lstrip('/')}"

    def _request(self, method: str, path: str, **kwargs) -> requests.Response:
        response = self.session.request(method, self._url(path), **kwargs)
        response.raise_for_status()
        return response

    def get(self, path: str, **kwargs) -> requests.Response:
        return self._request("GET", path, **kwargs)

    def post(self, path: str, **kwargs) -> requests.Response:
        return self._request("POST", path, **kwargs)

    def patch(self, path: str, **kwargs) -> requests.Response:
        return self._request("PATCH", path, **kwargs)

    def delete(self, path: str, **kwargs) -> requests.Response:
        return self._request("DELETE", path, **kwargs)


# ============================================================
# Implement JSONPlaceholderClient extending APIClient
# ============================================================
class JSONPlaceholderClient(APIClient):
    """Client for https://jsonplaceholder.typicode.com"""

    def __init__(self):
        super().__init__(
            "https://jsonplaceholder.typicode.com",
            default_headers={"Accept": "application/json"},
        )

    def get_user(self, user_id: int) -> dict:
        """Fetch a single user by ID."""
        response = self.get(f"/users/{user_id}")
        return response.json()

    def get_user_posts(self, user_id: int) -> list:
        """Fetch all posts for a specific user."""
        response = self.get("/posts", params={"userId": user_id})
        return response.json()

    def create_post(self, user_id: int, title: str, body: str) -> dict:
        """Create a new post (simulated). Returns the created post dict."""
        response = self.post("/posts", json={"title": title, "body": body, "userId": user_id})
        return response.json()

    def search_posts(self, query: str) -> list:
        """
        Client-side filter: fetch all posts and return those whose title
        contains `query` (case-insensitive).
        """
        response = self.get("/posts")
        posts = response.json()
        results = [post for post in posts if query.lower() in post['title'].lower()]
        return results


# ============================================================
# Demo (runs when you execute this file)
# ============================================================
if __name__ == "__main__":
    client = JSONPlaceholderClient()

    # Get user 5's profile and print name, email, city
    user = client.get_user(5)
    print("1. User 5 profile:")
    print(f"    Name: {user['name']}")
    print(f"    Email: {user['email']}")
    print(f"    City:  {user['address']['city']}")


    # Get user 5's posts and print count + first title
    print("\n2. User 5's posts:")
    posts = client.get_user_posts(5)
    if posts:
        print(f"    User 5 has {len(posts)} posts.")
        print(f"    User 5's first post title: {posts[0]['title']}")
    else:
        print("     User 5 has no posts.")

    # Create a post and print its id and title
    print("\n3. Create a new post:")
    created_post = client.create_post(1, "New Post", "This is a new project post")
    print(f"    Created post ID: {created_post['id']}")
    print(f"    Created post title: {created_post['title']}")

    # Search posts for keyword "qui" and print count + first 3 titles
    print("\n4. Search posts for 'qui':")
    posts = client.search_posts("qui")
    print(f"    Total matches: {len(posts)}")
    for post in posts[:3]:
        print(f"    Post Title: {post['title']}")

    # Expected output:
    # 1. User 5 profile:
    #    Name:  Chelsey Dietrich
    #    Email: Lucio_Hettinger@annie.ca
    #    City:  Roscoeview
    # ...