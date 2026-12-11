import subprocess
import time
service_name = "Spooler"
while True:
    result = subprocess.run(["sc", "query", service_name], capture_output=True, text=True)
    if "RUNNING" in result.stdout:
        print("The service is running")
    else:
        print("the service is not running")

    #time.sleep(60) 
##########################################################################

def monitor_service(service_name):
    while True:
        result = subprocess.run(["sc", "query", service_name], capture_output=True, text=True)
        if "RUNNING" in result.stdout:
            print(f"{service_name} is running.")
        else:
            print(f"{service_name} is not running.")


monitor_service("LAPTOP-QKOEB17H")  # Call the function with the desired service name