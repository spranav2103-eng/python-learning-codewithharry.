import os

directory = "/ppo pension"
for item in os.listdir(directory):
    print(os.path.join(directory, item))