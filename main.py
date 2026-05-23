# create a basic file handling project which performs CRUD operation


from pathlib import Path

def readfileandfolder():
    p=Path("")
    items=list(p.rglob("*"))
    for i,items in enumerate(items):
        print(f"{i+1} : {items}")


def createfile():
    try:
        readfileandfolder()
        name=input("Please tell your file name:")
        p=Path(name)
        if not p.exists():
            with open(p,"w") as f:
                data=input("What do you want to write in your file:")
                f.write(data)
            print("File created successfully")
        else:
            print("This file already exists")
            while True:
                option=input("Do you want to overwrite this file(1.yes & 2.No):")
                if option not in ("1","2"):
                    print("Please enter either 1 or 2")
                    continue                   
                elif option=="1":
                    with open(p,"w") as f:
                        data=input("What do you want to write in your file:")
                        f.write(data)
                    print("File created successfully")
                    break
                elif option=="2":
                    print("File has not been created!")
                    break
            
    except Exception as err:
        print(f"An error occured as {err}")



print("Press 1 for creatig a file")
print("Press 2 for reading a file")
print("Press 3 for updating a file")
print("Press 4 for deletion a file")

check=int(input("please tell your response:"))

if check==1:
    createfile()