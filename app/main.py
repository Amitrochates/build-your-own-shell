import sys


def main():
    # TODO: Uncomment the code below to pass the first stage
    while(True):
        sys.stdout.write("$ ")
        input = input()    
        supported_commands = ['exit', 'echo']     
        pass
        command = input.split()[0]
        if command in supported_commands:
            if(command == 'exit'):
                break
            elif (command.split()[0] == 'echo'):
                # output = " ".join(str(command.split()[1:]))
                output = " ".join(str(word) for word in command.split()[1:])
                sys.stdout.write( output + '\n')        
        else:
            sys.stdout.write(command)
            sys.stdout.write(": command not found\n")



if __name__ == "__main__":
    main()
