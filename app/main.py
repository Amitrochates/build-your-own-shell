from collections import deque
import sys
import os
import subprocess
from pathlib import Path
from . import utils
from itertools import islice


def main():
    # TODO: Uncomment the code below to pass the first stage    
    # executable_paths = utils.traverse_path(os.environ.get('PATH'))    
    while(True):
        sys.stdout.write("$ ")
        full_input = input()   
        path_history_file = os.path.join(os.getcwd(), '.my_shell_history')
        utils.write_to_history(path_history_file, full_input)

        supported_commands = ['exit', 'echo', "type", "pwd", "cd", "history"]           
        type_query = None  
        pass
        full_input_list = full_input.split()
        # print(full_input_list)
        command = full_input_list[0]
        
        if len(full_input_list) > 1: 
            type_query = full_input_list[1]
            
        # print(command)
        # print(type_query)
        executable_command = utils.check_executable(command) 
        if command in supported_commands:
            if (command == 'type' and type_query):                
                if type_query in supported_commands:
                    sys.stdout.write(type_query + ' is a shell builtin' + '\n')  
                else:
                    match = utils.check_executable(type_query)
                    if match:                     
                        sys.stdout.write(type_query + ' is ' + match + '\n') 
                    else:                    
                        sys.stdout.write(type_query)
                        sys.stdout.write(": not found\n")              
            elif(command == 'exit'):
                break
            elif (command.split()[0] == 'echo'):
                # output = " ".join(str(command.split()[1:]))
                output = " ".join(str(word) for word in full_input.split()[1:])
                sys.stdout.write( output + '\n')  
            elif (command == 'pwd'):
                sys.stdout.write(os.getcwd() + '\n') 
            elif (command == 'cd'):
                if len(full_input_list) > 1:
                    utils.do_cd(full_input_list[1])
            elif (command == 'history'):
                # if len(full_input_list) > 1 and full_input_list[1] == '-r':
                #     input_file_path = full_input_list[2] 
                #     if os.path.isfile(input_file_path):
                #         with open(input_file_path, 'r') as f:
                #             for line in f:
                #                 utils.write_to_history(path_history_file, line.strip())
                            
                # elif len(full_input_list) > 1 and full_input_list[1] == '-w':
                #     pass
                # else:
                with open(path_history_file, 'r') as f:
                    #sys.stdout.write("START")
                    if len(full_input_list) > 1 and full_input_list[1].isdigit():
                        limit = int(full_input_list[1])
                        lines = deque(enumerate(f, 1), maxlen=limit)
                    else:
                        lines = (enumerate(f, 1))
                        
                    for i, line in lines:
                        sys.stdout.write(f"{i} {line}")                    
                        #sys.stdout.write("STOP")
                # else:
                #     utils.do_cd(str(Path.home()))
        elif executable_command:
            command_result = subprocess.run(full_input_list)
            # sys.stdout.write(command_result.stdout)
        else:
            sys.stdout.write(command)
            sys.stdout.write(": command not found\n")



if __name__ == "__main__":
    main()
