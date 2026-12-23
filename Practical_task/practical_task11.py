# Store and retrieve student records using file handling.

# Store student records
def store_records():
    f = open("student_records.txt", "w")

    f.write("Alice,20,A\n")
    f.write("Bob,22,B\n")
    f.write("Charlie,21,A\n")

    f.close()
    print("Records stored successfully!")


# Retrieve student records
def retrieve_records():
    f = open("student_records.txt", "r")

    print("Student Records:")
    for line in f:
        print(line)

    f.close()


# Main program
store_records()
retrieve_records()