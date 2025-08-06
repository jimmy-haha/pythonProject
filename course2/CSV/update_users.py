from csv import DictReader, DictWriter

"""
For this exercise, you'll be working with a file called users.csv .
Each row of data consists of two columns: a user's first name, and a user's last name.

Implement the following function:
update_users : Takes in an old first name, an old last name, a new first name, and a new last name.
Updates the users.csv file so that any user whose first and last names match the old first and last names are updated to
the new first and last names. The function should return a count of how many users were updated.
"""

'''
update_users("Grace", "Hopper", "Hello", "World") # Users updated: 1.
update_users("Colt", "Steele", "Boba", "Fett") # Users updated: 2.
update_users("Not", "Here", "Still not", "Here") # Users updated: 0.
'''


def update_users(old_first, old_last, new_first, new_last):
    with open("files/users.csv", "r") as file:
        csv_reader = DictReader(file)
        rows = list(csv_reader)

    count = 0
    with open("files/users.csv", "w", newline='') as file:
        headers = ["First Name", "Last Name"]
        csv_writer = DictWriter(file, fieldnames=headers)
        csv_writer.writeheader()

        for row in rows:
            if row["First Name"] == old_first and row["Last Name"] == old_last:
                csv_writer.writerow({
                    "First Name": new_first,
                    "Last Name": new_last
                })
                count += 1
            else:
                csv_writer.writerow(row)
    
    return f"Users updated: {count}."


def update_users1(old_first, old_last, new_first, new_last):
    with open("users.csv", "r+") as file:
        user_reader = DictReader(file)
        user_dicts = list(user_reader)
        count = 0
        
        # 获取原始的列名
        headers = user_reader.fieldnames
        
        for user_dict in user_dicts:
            if user_dict.get("First Name") == old_first and user_dict.get("Last Name") == old_last:
                user_dict["First Name"] = new_first
                user_dict["Last Name"] = new_last
                count += 1
        
        file.seek(0)
        file.truncate()  # 截断文件，避免残留内容
        
        dict_writer = DictWriter(file, fieldnames=headers)
        dict_writer.writeheader()
        for updated_user_dict in user_dicts:
            dict_writer.writerow(updated_user_dict)
        
        return count  # 返回数字而不是字符串


def update_users2(old_first, old_last, new_first, new_last):
    with open("users.csv", "r+") as file:
        user_reader = DictReader(file)
        headers = user_reader.fieldnames
        user_dicts = list(user_reader)
        count = 0
        for user_dict in user_dicts:
            if user_dict.get("First Name") == old_first and user_dict.get("Last Name") == old_last:
                user_dict["First Name"] = new_first
                user_dict["Last Name"] = new_last
                count += 1

        file.seek(0)
        dict_writer = DictWriter(file, fieldnames=headers)
        dict_writer.writeheader()
        for updated_user_dict in user_dicts:
            dict_writer.writerow(updated_user_dict)

        return f"Users updated: {count}."
    

"""
根据条件删除csv文件的内容, 其实就是重新写一个csv文件

"""

from csv import reader, writer


def delete_users(first, last):
    with open("users.csv") as read_file:
        csv_reader = reader(read_file)
        rows = list(csv_reader)
    
    with open("users.csv", "w") as write_file:
        csv_writer = writer(write_file)
        
        count = 0
        for row in rows:
            if row[0] == first and row[1] == last:
                count += 1
                continue
            csv_writer.writerow(row)
        
        return f"Users deleted: {count}."

