# Prompting the user to enter a filname to be read
filename = input("Enter the filename to read: ")
try:
    # Step 2: Open the file for reading
    file = open("./Week4/Joshua_Contacts.pdf", "r")
    content = file.read()
    print("Original content:", content)
    file.close()
    # Step 3: Write modified version (uppercase) to a new file
    new_filename = "modified_" + filename
    file = open("./Week4/Joshua_Contacts.pdf", "w")
    file.write("".join(content).upper())
    file.close()
    print("Modified content saved as", new_filename)
except FileNotFoundError:
    print("File not found, please check the filename and try again.")
except PermissionError:
    print("You don’t have permission to read this file.")
except Exception as e:
    print("An unexpected error occurred:", e)
