import requests

# 进入到文件夹, 在iterm里面进行解压: gunzip AEM00041218.csv.gz

url = "https://www1.ncdc.noaa.gov/pub/data/ghcn/daily/by_station/"


def construct_url(file_name):
    return f"{url}{file_name}"


def down_load(url, file_name):
    response = requests.get(url)
    with open(file_name, "wb") as f:
        f.write(response.content)


with open("stations.txt", "r") as file:
    content = file.readlines()
    for prefix in content:
        file_name = prefix.strip() + ".csv.gz"
        url = construct_url(file_name)
        print(url)
        down_load(url, file_name)
