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



def tampilkan_profil(data):
    print("\n===== PROFIL GITHUB =====")
    print(f"Username       : {data['login']}")
    print(f"Nama           : {data['name']}")
    print(f"Public Repos   : {data['public_repos']}")
    print(f"Followers      : {data['followers']}")
    print(f"Following      : {data['following']}")
    print(f"Tanggal Dibuat : {data['created_at']}")



# Program Utama
print("===== GITHUB PROFILE VIEWER =====")

username = input("Masukkan username GitHub: ")

data_user = ambil_user(username)

if data_user is None:
    print("User GitHub tidak ditemukan.")
else:
    tampilkan_profil(data_user)

    data_repo = ambil_repo(username)

    if data_repo is not None:
        print("\n===== DAFTAR REPOSITORY =====")

        for repo in data_repo[:5]:
            print(f"Nama Repository : {repo['name']}")
            print(f"Bahasa          : {repo['language']}")
            print("-" * 35)
    else:
        print("Gagal mengambil data repository.")
