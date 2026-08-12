import os

directory = "."
# here write the path of the directory you want to list the files from.
for item in os.listdir(directory):
    print(os.path.join(directory, item))
    # print(contents) # type: ignore
