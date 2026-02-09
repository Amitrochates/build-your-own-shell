import sys


def main():
    # TODO: Uncomment the code below to pass the first stage
    while(True):
        sys.stdout.write("$ ")
        command = input() 
        pass
        if(command == 'exit'):
            break
        sys.stdout.write(command)
        sys.stdout.write(": command not found\n")



if __name__ == "__main__":
    main()
