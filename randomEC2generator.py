import random
import string

def generate_ec2_names():
    ec2instances = int(input("How many EC2 instances they want names for? "))
    departmentName = input("What department are the EC2 instances for? Valid options include Marketing, Accounting and FinOps: ")
    if departmentName != "Marketing" and departmentName != "Accounting" and departmentName != "FinOps":
        print("Invalid department name. Please enter Marketing, Accounting or FinOps.")
    else:
        for i in range(ec2instances):
            random_number = random.choice(string.ascii_uppercase) + random.choice(string.ascii_uppercase) + str(random.randint(1000, 9999))
            print(f"EC2 instance name: EC2-{departmentName}-{random_number}")

if __name__ == "__main__":
    generate_ec2_names()