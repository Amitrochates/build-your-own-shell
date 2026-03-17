from shlex import shlex
import sys

from . import utils
import subprocess
import os
from dataclasses import dataclass

@dataclass
class CommandOutput:
    returncode: int
    stdout: str
    stderr: str    
def execute_command(input_list, history, fresh_history, stdin_data=None) -> CommandOutput:
        # print("Executing command:", input_list) 
        supported_commands = ['exit', 'echo', "type", "pwd", "cd", "history"]

        if len(input_list) == 0:
            return CommandOutput(
                returncode=0,
                stdout="",
                stderr=""
            )

        # Detect pipe/logic operators
        pipe_index = None 
        for i, token in enumerate(input_list):        
            if token in ('|', '&&', '||'):
                pipe_index = i                
                break       

        # Handle pipe: run first half (built-in or external), pipe stdout into second half
        if pipe_index is not None:
            first_command = input_list[:pipe_index]
            second_command = input_list[pipe_index + 1:]

            first_result = execute_command(first_command, history, fresh_history)

            if second_command[0] in supported_commands:
                # Second command is also a built-in — pass stdout as stdin_data
                return execute_command(second_command, history, fresh_history, stdin_data=first_result.stdout)
            else:
                # Second command is an external process
                p2 = subprocess.run(second_command, input=first_result.stdout, capture_output=True, text=True)
                return CommandOutput(
                    returncode=p2.returncode,
                    stdout=p2.stdout,
                    stderr=p2.stderr
                )

        command = input_list[0]
        input_query = input_list[1] if len(input_list) > 1 else None

        executable_command = utils.get_executable_path(command) 
        # print("executable_command:", executable_command)
        if command in supported_commands:
            if (command == 'type' and input_query):                
                if input_query in supported_commands:
                    command_output = input_query + ' is a shell builtin' + '\n'
                    return CommandOutput(
                        returncode=0,
                        stdout=command_output,
                        stderr=""
                    )
                else:
                    match = utils.get_executable_path(input_query)
                    if match:                     
                        command_output = input_query + ' is ' + match + '\n' 
                        return CommandOutput(
                        returncode=0,
                        stdout=command_output,
                        stderr=""
                        )
                    else:                    
                        command_output = input_query + ": not found\n"               
                        return CommandOutput(
                        returncode=0,
                        stdout=command_output,
                        stderr=""
                        )
            elif(command == 'exit'):
                # we should handle exit codes here
                utils.save_to_history(fresh_history)
                sys.exit(0)               
            elif (command.split()[0] == 'echo'):                
                output = " ".join(str(word) for word in input_list[1:])
                command_output =  output + '\n'
                return CommandOutput(
                returncode=0,
                stdout=command_output,
                stderr=""
                )  
            elif (command == 'pwd'):
                command_output = os.getcwd() + '\n' 
                return CommandOutput(
                returncode=0,
                stdout=command_output,
                stderr=""
                )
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
                    command_output = ""
                    for i, command in enumerate(subset, start_index):   
                        command_output = command_output + f"{i} {command}\n"
                    return CommandOutput(
                            returncode=0,
                            stdout=command_output,
                            stderr=""
                        )
                     
              
        elif executable_command:    
           
            command_result = subprocess.run(input_list, input=stdin_data, capture_output=True, text=True)             
            return CommandOutput(
                returncode=command_result.returncode,
                stdout=command_result.stdout,
                stderr=command_result.stderr
            )
        else:
            # command_output = command + ": command not found\n"            
            return CommandOutput(
                returncode=127, 
                stdout="",
                stderr=f"{command}: command not found\n"
            )
