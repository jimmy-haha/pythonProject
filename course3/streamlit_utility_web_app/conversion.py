import pandas


def convert_excel_to_json(file_name):
    df = pandas.read_excel(file_name)
    json = df.to_json(orient="records")
    return json


def convert_excel_to_csv(file_name):
    df = pandas.read_excel(file_name)
    content = df.to_csv(index=False)
    return content


