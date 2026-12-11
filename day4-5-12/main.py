import os
print(os.name)
#get current working directory
print(os.getcwd())
#get computer name
print(os.getenv("COMPUTERNAME"))
#list all files and directories in current directory
print(os.listdir())
#create a new directory
#os.mkdir("folder1")
#os.mkdir("folder2")
#os.mkdir("folder3")
#remove a directory
#os.rmdir("folder3")

## \escape character \n \t \u
backup_directory1 = "D:/python/python-code/python/day4-5-12/backupdir"
## r "" # raw string
backup_directory2 = r"D:\python\python-code\python\day4-5-12\backupdir"

backup_directory = "D:\\python\\python-code\\python\\day4-5-12\\backupdir"
if not os.path.exists(backup_directory):
    os.makedirs(backup_directory)   

#backup_directory = "D:/python/python-code/python/day4-5-12/backupdir"

os.makedirs(backup_directory, exist_ok=True)

