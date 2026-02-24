from . import utils
import subprocess
def execute_command(input):
        supported_commands = ['exit', 'echo', "type", "pwd", "cd", "history"]           
        input_query = None  
        command_output = None
        pass
        input_list = input.split()        
        command = input_list[0]
        
        if len(input_list) > 1: 
            input_query = input_list[1]
            
        # print(command)
        # print(input_query)
        executable_command = utils.check_executable(command) 
        if command in supported_commands:
            if (command == 'type' and input_query):                
                if input_query in supported_commands:
                    command_output = input_query + ' is a shell builtin' + '\n'
                else:
                    match = utils.check_executable(input_query)
                    if match:                     
                        command_output = input_query + ' is ' + match + '\n' 
                    else:                    
                        command_output = input_query
                        command_output = ": not found\n"              
            elif(command == 'exit'):
                utils.save_to_history(fresh_history)
                return 
            elif (command.split()[0] == 'echo'):
                # output = " ".join(str(command.split()[1:]))
                output = " ".join(str(word) for word in input.split()[1:])
                command_output =  output + '\n'  
            elif (command == 'pwd'):
                command_output = os.getcwd() + '\n' 
            elif (command == 'cd'):
                if len(input_list) > 1:
                    utils.do_cd(input_list[1])
            elif (command == 'history'):
                if input_query == '-r':
                    input_file_path = input_list[2] 
                    if os.path.isfile(input_file_path):
                        with open(input_file_path, 'r') as f:
                            for line in f:
                                stripped = line.strip()
                                if stripped:   
                                    history.append(stripped)
                            
                
                elif input_query == '-w':                
                    input_file_path = input_list[2]
                    utils.write_to_history(input_file_path, history)
                elif input_query == '-a':
                    input_file_path = input_list[2]
                    utils.write_to_history(input_file_path, fresh_history)
                    fresh_history.clear() 
                else:
                    if input_query and input_query.isdigit():                                                        
                        limit = int(input_query)
                        subset = history[-limit:]
                    else:
                        subset = history                    
                    start_index = len(history) - len(subset) + 1
                    for i, command in enumerate(subset, start_index):   
                        command_output = f"{i} {command}\n"
                     
              
               
        elif executable_command:
            command_result = subprocess.run(input_list, capture_output=True, text=True) 
            # print(command_result)   
            command_output = command_result.stdout        
        else:
            command_output = command + ": command not found\n"            
