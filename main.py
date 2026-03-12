import sys
import pyperclip # Better for Windows clipboard handling
import json

SAVED_DATA = "clipboard.json"

def save_data(filepath, data):
    with open(filepath, "w") as f:
        json.dump(data, f)

def load_data(filepath):
    try:
        with open(filepath, "r") as f:
            data = json.load(f)
            return data
    except:
        return {}
        
#print(sys.argv) argv --> a list that stores command-line arguments passed to a Python script
#print(sys.argv[1:]) slice -> esimest elementi ei võta

if len(sys.argv) == 2:
    command = sys.argv[1]
    data = load_data(SAVED_DATA)
    
    if command == "save":
        key = input("Enter a key: ")
        data[key] = pyperclip.paste()
        save_data(SAVED_DATA, data)
        print("Data saved!")
    elif command == "load":
        key = input("Enter a key: ")
        if key in data:
            pyperclip.copy(data[key])
            print("Data copied to clipboard.")
        else:
            print("Key does not exist.")
        print("load")
    elif command == "list":
        print(data)
    else:
        print("Unknown command")
else:
    print("Please pass exactly one command.")
    
    #DELETE || kui aus olla saab overwrite ka. Delete pole nii tähtis
    