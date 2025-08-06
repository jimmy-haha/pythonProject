
dic = {}
dic["A"] = "孙悟空"
dic["B"] = "猪八戒"
dic["B"] = "唐僧"
print(f"key相同会被后面的替换掉 {dic}")
dic["C"] = []


class DIC:

    def append_value(dic, key, value):
        if key not in dic:
            dic[key] = value
        else:
            if isinstance(dic[key], list):
                dic[key].append(value)
            else:
                dic[key] = [dic[key], value]


dic = {}
DIC.append_value(dic, "A", "孙悟空")
DIC.append_value(dic, "A", "金箍棒")
DIC.append_value(dic, "A", "筋斗云")
DIC.append_value(dic, "B", "猪八戒")

print(dic)


