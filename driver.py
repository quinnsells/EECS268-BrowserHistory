from executive import Executive

if __name__ == "__main__":
    file_name = input("Enter the input file name: ")
    exec_obj = Executive(file_name)
    exec_obj.run()