import pandas as pd
import requests


def request_data_from_remote(start_date, end_date):
    url = "https://earthquake.usgs.gov/fdsnws/event/1/query"
    params = {
        'format': 'geojson',
        'starttime': start_date,
        'endtime': end_date
    }
    response = requests.get(url, params=params)
    json = response.json()
    print(json)
    return json


def extract_data(raw_data):
    clean_data = []
    for feature in raw_data['features']:
        clean_data.append({"magnitude": feature['properties']['mag'],
                           "place": feature['properties']['place'],
                           "longitude": feature['geometry']['coordinates'][0],
                           "latitude": feature['geometry']['coordinates'][1],
                           "height": feature['geometry']['coordinates'][2]
                           })
    
    return clean_data


def save_to_csv(clean_data, path):
    df = pd.DataFrame(clean_data)
    df.to_csv(path, index=False)
    
    
raw_data = request_data_from_remote("2025-05-01", "2025-05-02")

# 抽取出 地方, 震级, 经度, 纬度
clean_data = extract_data(raw_data)
save_to_csv(clean_data, "files/earthquake.csv")