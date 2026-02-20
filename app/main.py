from collections import deque
import sys
import os
import subprocess
from pathlib import Path
from . import utils
from itertools import islice
import readline

def main():
    # print(readline)
    # TODO: Uncomment the code below to pass the first stage    
    # executable_paths = utils.traverse_path(os.environ.get('PATH'))    
    history = [] 
    fresh_history = []
    utils.load_from_history(history)
    while(True):
        # sys.stdout.write("$ ")
        full_input = input("$ ")
        
        
        # if input == "^[[A":
        #     sys.stdout.write(history[-1] + '\n')
        history.append(full_input)   
        fresh_history.append(full_input)      
        
        
        
        # utils.write_to_history(history, full_input)

        supported_commands = ['exit', 'echo', "type", "pwd", "cd", "history"]           
        input_query = None  
        pass
        full_input_list = full_input.split()
        # print(full_input_list)
        command = full_input_list[0]
        
        if len(full_input_list) > 1: 
            input_query = full_input_list[1]
            
        # print(command)
        # print(input_query)
        executable_command = utils.check_executable(command) 
        if command in supported_commands:
            if (command == 'type' and input_query):                
                if input_query in supported_commands:
                    sys.stdout.write(input_query + ' is a shell builtin' + '\n')  
                else:
                    match = utils.check_executable(input_query)
                    if match:                     
                        sys.stdout.write(input_query + ' is ' + match + '\n') 
                    else:                    
                        sys.stdout.write(input_query)
                        sys.stdout.write(": not found\n")              
            elif(command == 'exit'):
                utils.save_to_history(fresh_history)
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
                if input_query == '-r':
                    input_file_path = full_input_list[2] 
                    if os.path.isfile(input_file_path):
                        with open(input_file_path, 'r') as f:
                            for line in f:
                                stripped = line.strip()
                                if stripped:   # Only true if not empty after stripping
                                    history.append(stripped)
                            
                # elif len(full_input_list) > 1 and full_input_list[1] == '-w':
                #     pass
                # else:
                elif input_query == '-w':                
                    input_file_path = full_input_list[2]
                    utils.write_to_history(input_file_path, history)
                elif input_query == '-a':
                    input_file_path = full_input_list[2]
                    utils.write_to_history(input_file_path, fresh_history)
                    fresh_history.clear()  # Clear the fresh history after appending to the file
                else:
                    if input_query and input_query.isdigit():                                                        
                        limit = int(input_query)
                        subset = history[-limit:]
                    else:
                        subset = history                    
                    start_index = len(history) - len(subset) + 1
                    for i, command in enumerate(subset, start_index):   
                        sys.stdout.write(f"{i} {command}\n")
                     
              
                # with open(path_history_file, 'r') as f:
                #     #sys.stdout.write("START")
                #     if len(full_input_list) > 1 and full_input_list[1].isdigit():
                #         limit = int(full_input_list[1])
                #         lines = deque(enumerate(f, 1), maxlen=limit)
                #     else:
                #         lines = (enumerate(f, 1))
                        
                #     for i, line in lines:
                #         sys.stdout.write(f"{i} {line}")                    
                #         #sys.stdout.write("STOP")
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
