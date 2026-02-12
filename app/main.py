import sys
import os

from pathlib import Path
from . import utils

def main():
    # TODO: Uncomment the code below to pass the first stage    
    # executable_paths = utils.traverse_path(os.environ.get('PATH'))    
    while(True):
        sys.stdout.write("$ ")
        full_input = input()    
        supported_commands = ['exit', 'echo', "type"]   
        all_paths = os.environ.get('PATH').split(':')
        type_query = None  
        pass
        full_input_list = full_input.split()
        command = full_input_list[0]
        
        if len(full_input_list) > 1: 
            type_query = full_input_list[1]
            
        # print(command)
        # print(type_query)
        
        if command in supported_commands:
            if (command == 'type' and type_query):
                match = next((path for path in all_paths if os.path.join(path, type_query) and os.access(os.path.join(path, type_query), os.X_OK)), None)
                if type_query in supported_commands:
                    sys.stdout.write(type_query + ' is a shell builtin' + '\n')  
                elif match:                     
                    sys.stdout.write(type_query + ' is ' + match + '/' + type_query + '\n') 
                else:                    
                    sys.stdout.write(type_query)
                    sys.stdout.write(": not found\n")              
            elif(command == 'exit'):
                break
            elif (command.split()[0] == 'echo'):
                # output = " ".join(str(command.split()[1:]))
                output = " ".join(str(word) for word in full_input.split()[1:])
                sys.stdout.write( output + '\n')        
        else:
            sys.stdout.write(command)
            sys.stdout.write(": command not found\n")



if __name__ == "__main__":
    main()
