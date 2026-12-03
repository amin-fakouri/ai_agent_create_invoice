import requests

proxy = "socks5h://72.195.34.42:4145"
proxies = {
    "http": proxy,
    "https": proxy
}

try:
    response = requests.get(
        "https://api.telegram.org",
        proxies=proxies,
        timeout=15
    )

    print("Status:", response.status_code)
    print("Connected!")

except Exception as e:
    print("Failed:", e)