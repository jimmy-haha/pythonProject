import datetime
import os
import shutil

download = "Downloads"

working_directory = os.path.dirname(os.path.abspath(__file__))
backup_path = os.path.join(working_directory, "Backup")

root, dirs, files = next(os.walk(os.path.dirname(os.path.abspath(__file__))))
if not os.path.exists(os.path.join(working_directory, "Backup")):
    os.mkdir(backup_path)

timestamp_directory = datetime.datetime.now().strftime('%Y%m%d%H%M%S')
os.mkdir(f"{backup_path}/{timestamp_directory}")

backup_timestamp_directory = os.path.join(backup_path, timestamp_directory)
for root, dirs, files in os.walk(download):
    for file in files:
        shutil.move(os.path.join(root, file), os.path.join(backup_timestamp_directory, file))
        
    for dir in dirs:
        shutil.move(os.path.join(root, dir), os.path.join(backup_timestamp_directory, dir))









