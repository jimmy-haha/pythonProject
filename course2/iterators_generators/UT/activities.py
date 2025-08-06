# => 执行UT的方式 python3 UT.py -v
def eat(food, is_healthy):
    ending = "because YOLO!"
    if is_healthy:
        ending = "because my body is a temp"
    return f"I'm eating {food}, {ending}"


def nap(num_hours):
    pass