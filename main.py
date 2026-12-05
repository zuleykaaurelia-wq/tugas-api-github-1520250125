import requests

def ambil_user(username):
    url = f"https://api.github.com/users/{username}"

    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        return response.json()
    else:
        return None



def ambil_repo(username):
    url = f"https://api.github.com/users/{username}/repos"

    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        return response.json()
    else:
        return None

