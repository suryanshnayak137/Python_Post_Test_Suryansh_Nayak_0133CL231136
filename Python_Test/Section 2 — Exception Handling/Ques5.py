filename = input("\nEnter filename: ")
 
try:
    with open(filename, 'r') as f:
        lines = f.readlines()
 
    if len(lines) == 0:
        print("File is empty!")
    else:
        print("Total number of lines:", len(lines))
 
except FileNotFoundError:
    print("File does not exist!")
 
finally:
    print("Operation complete!")