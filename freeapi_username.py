import requests

def fetch_random_user_freeapi():
    url = "https://randomuser.me/api/"

    response = requests.get(url)
    data = response.json()

    print(data)  

    if "results" in data:
        user_data = data["results"][0]
        username = user_data["login"]["username"]
        return username
    else:
        raise Exception("Failed to fetch user data")

def main():
    try:
        username = fetch_random_user_freeapi()
        print(f"Username: {username}")

    except Exception as e:
        print(e)

if __name__ == "__main__":
    main()