##loops
## for i in range(1, 11):
##     print(i)
print(range(5))
for i in range(5):
    print(i)


for i in range(1, 11):
    if i % 2 == 0:
        print(i)
print ("###########################################################")
for i in range(0, 10,2):
    print(i)

print ("###########################################################")
# while loop in python
i = 1

while i <= 5:
    print(i)
    i += 1


############################################################################################################
#Task 1
import subprocess
import time
service_name = "Spooler"
print("Starting Windows Service Monitoring...")
while True:
    result = subprocess.run(["sc", "query", service_name], capture_output=True, text=True)
    if "RUNNING" in result.stdout:
        print(f"{service_name} is running.")
    else:
        print(f"{service_name} is not running.")
    time.sleep(5)  # Check every 5 seconds
#task 2
#use function in above task to pass service  name as parameter then it should start monitoring that service
def monitor_service(service_name):