from collections import defaultdict
import hashlib
import json
import time
from datetime import datetime

print("hello world " * 10)
print(1+1)

print("Hello " * 4)

print(datetime.now())
print(time.time())


def load_config():
    with open('config/db_config.json', 'r', encoding='utf-8') as file:
        configs = json.load(file)
        return configs['GLOBAL']


print(load_config())
# 可以用Map一样get获取属性
print(load_config().get('SYNC_TABLE'))
# 可以用数组下标的方式获取
print(load_config()['SYNC_TABLE'])


if load_config()['split']:
    print(11111111)

print(2222222)

print(int(hashlib.md5("vin_1900".encode('UTF-8')).hexdigest()[0:2], 16) % 10)


# slice
ssn = "#8474634932"
print(ssn[1:])