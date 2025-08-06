"""

读取csv两种方式,
1, reader. 每一行都是一个[], 元素用逗号分割
2. DictReader. 每一行都是一个dict, java里面俗称一个Map

"""

from csv import reader

with open("files/fighters.csv") as file:
    content = reader(file, delimiter=",")
    for fighter in content:
        wan = "666"
        print(fighter)

from csv import DictReader

with open("files/fighters.csv") as f:
    content = DictReader(f, delimiter=",")
    for fighter in content:
        print(fighter)

"""
写入csv: writer
需求: 把fighter的内容写到streaming_fighter中去, 并且内容被upper()
"""
from csv import writer

with open("files/fighters.csv") as file:
    csv_reader = reader(file)
    fighter_upper = [[data.upper() for data in fighter] for fighter in csv_reader]
with open("files/streaming_fighter.csv", "w") as file:
    csv_writer = writer(file)
    for fighter in fighter_upper:
        csv_writer.writerow(fighter)

"""
写入csv:DictWriter
需求:
1. 写入csv
2. csv内容就是fighter
3. 需要把内容中的cm, 变成inch
    cm 到 inch是 乘以 0.3937

"""
from csv import DictWriter


def cm_to_inch(cm):
    return float(cm) * 0.3937


with open("files/fighters.csv") as file:
    csv_reader = DictReader(file)
    fighter_dict_list = list(csv_reader)
    # 错误的推到, lambda中不能包含=, 语句,只能包含表达式
    # lst = list(map(lambda fighter: fighter["Height (in cm)"] = cm_to_inch(fighter.get("Height (in cm)"), fighters))
    
    # 使用推导式的方式
    lst_dicts = [{
        **fighter,  # unpack dict
        "Height (in cm)": cm_to_inch(fighter.get("Height (in cm)"))
    }
        for fighter in fighter_dict_list]
    
    # 使用lambda方式
    lst1 = list(map(lambda ft: {
        **ft,
        "Height (in cm)": ft.get("Height (in cm)")
    }, fighter_dict_list))
    
    with open("files/inches_fighter.csv", "w") as file:
        headers = ["Name", "Country", "Height (in cm)"]
        dict_writer = DictWriter(file, fieldnames=headers)
        dict_writer.writeheader()
        for dic in lst_dicts:
            dict_writer.writerow(dic)

"""
需求: 有一个csv 的file
first name, last name

判断传入的一个名字在csv中的index是多少? 如果没有找到返回一句话, 不抛出异常
"""


def find_user(first, last):
    try:
        with open("users.csv") as file:
            csv_reader = reader(file)
            index = list(csv_reader).index([first, last])
    except ValueError:
        return f"{first} {last} not found."
    else:
        return index


"""替代实现方式"""


def find_user_2(first_name, last_name):
    with open("users.csv") as file:
        csv_reader = reader(file)
        for (index, row) in enumerate(csv_reader):
            first_name_match = first_name == row[0]
            last_name_match = last_name == row[1]
            if first_name_match and last_name_match:
                return index
        return f"{first_name} {last_name} not found."
