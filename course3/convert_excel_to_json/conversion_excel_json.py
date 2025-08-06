import pandas


def convert_excel_to_json():
    df = pandas.read_excel("file/europe.xlsx")
    df.to_json("json/europe.json", orient="records")


def convert_excel_to_csv():
    df = pandas.read_excel("file/europe.xlsx")
    df.to_csv("json/europe.csv", index=False)


convert_excel_to_csv()
