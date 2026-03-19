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
         # i
        # input_list = ['tail', '--version']       
        
        # print("Pipe index:", pipe_index)
        supported_commands = ['exit', 'echo', "type", "pwd", "cd", "history"]                   
        input_query = None          
        pass        
        if len(input_list) == 0:
            return CommandOutput(
                returncode=0,
                stdout="",
                stderr=""
            )
        command = input_list[0]
        
        if len(input_list) > 1: 
            input_query = input_list[1]
            
        # Find all pipe indices
        pipe_indices = []
        for i, token in enumerate(input_list):        
            if token in ('|', '&&', '||'):
                pipe_indices.append(i)

        # print(command)
        # print(input_query)
        executable_command = utils.get_executable_path(command) 
        # print("executable_command:", executable_command)
        
        # Handle piped commands (multiple pipes)
        if pipe_indices:
            # Split input into multiple commands
            commands = []
            start = 0
            for pipe_idx in pipe_indices:
                commands.append(input_list[start:pipe_idx])
                start = pipe_idx + 1
            commands.append(input_list[start:])  # Add the last command
            
            # If last command is a builtin, execute it and ignore pipes
            if commands[-1][0] in supported_commands:
                return execute_command(commands[-1], history, fresh_history)
            
            processes = []
            
            for i, cmd in enumerate(commands):
                cmd_name = cmd[0]
                
                if cmd_name in supported_commands:
                    # Execute builtin and pipe its output
                    output = execute_command(cmd, history, fresh_history)
                    # Create pipe from builtin output for next command
                    p = subprocess.Popen(['cat'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
                    p.stdin.write(output.stdout)
                    p.stdin.close()
                    processes.append(p)
                else:
                    # Execute external command
                    if i == 0:
                        # First command in pipe
                        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, text=True)
                    else:
                        # Subsequent command, pipe from previous
                        p = subprocess.Popen(cmd, stdin=processes[-1].stdout, stdout=subprocess.PIPE, text=True)
                        processes[-1].stdout.close()
                    
                    processes.append(p)
            
            # Print output from last command
            if processes:
                last_process = processes[-1]
                for line in last_process.stdout:
                    print(line, end="")
                last_process.wait()
            
            # Wait for all processes
            for p in processes:
                p.wait()
            
            return CommandOutput(
                returncode=processes[-1].returncode if processes else 0,
                stdout="",
                stderr=""
            )
        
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
                    if len(input_list) > 2:
                        input_file_path = input_list[2] 
                        if os.path.isfile(input_file_path):
                            with open(input_file_path, 'r') as f:
                                for line in f:
                                    stripped = line.strip()
                                    if stripped:   
                                        history.append(stripped)
                
                elif input_query == '-w':                
                    if len(input_list) > 2:
                        input_file_path = input_list[2]
                        utils.write_to_history(input_file_path, history)
                elif input_query == '-a':
                    if len(input_list) > 2:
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
            command_result = subprocess.run(input_list, capture_output=True, text=True)             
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
