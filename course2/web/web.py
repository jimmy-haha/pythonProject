# 1. DNS lookup
# 2. computer makes a request to a server
# 3. server processes the request
# 4. server issues a response

# 安装requests
# python2 -m pip install requests
import requests

res = requests.get("https://www.jetbrains.com/")
print(res)

# REQUEST HEADERS
# REQUEST HEADERS
# REQUEST HEADERS
response = requests.get(
    "https://www.jetbrains.com/",
    headers={
        "header1": "value1",
        "header2": "value2"
    },
    params={
        "key1": "value1",
        "key2": "value2"
    }
)

url = "https://icanhazdadjoke.com/"
response = requests.get(url, headers={"Accept": "text/plain"})
print(response.text)

response = requests.get(url, headers={"Accept": "application/json"})
print(response.json()['joke'])

# QUERY STRING: 类似于?key1=value1&key2=value2
# QUERY STRING: 类似于?key1=value1&key2=value2
# QUERY STRING: 类似于?key1=value1&key2=value2
# 格式

# response = requests.get("http://www.example.com?key1=value1&key2=value2")

response = requests.get(
    url + "/search",
    headers={
        "Accept": "application/json"
    },
    params={
        "term": "cat",
        "limit": "3"
    }
)

print(response.json()['results'])
