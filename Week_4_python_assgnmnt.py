# Program to read a file, modify its content, and save it to a new file with error handling

def read_and_modify_file():
    input_file = input("Enter the file name to read: ")
    try:
        # Open and read the file
        with open(input_file, "r") as file:
            content = file.readlines()
        # Modify content (example: convert all text to uppercase)
        modified_content = [line.upper() for line in content]
        # Creating a new file name
        output_file = "modified_" + input_file
        # Write modified content to new file
        with open(output_file, "w") as file:
            file.writelines(modified_content)
        print(f"File successful! Modified version saved as '{output_file}'.")
    except FileNotFoundError:
        print("File not found. Please check the file name and try again.")

# Run the program
read_and_modify_file()
