from collections import deque
from pydoc import text
import shlex
import sys
import os
import subprocess
from pathlib import Path
from . import execute_command
from . import utils
from itertools import islice
import readline
import rlcompleter




def custom_completer(text, state):
    COMMANDS = ['exit', 'history', 'execute', 'echo', 'codecrafters']     
    buffer = readline.get_line_buffer()
    

    tokens = buffer.split()    
        
    if len(tokens) == 0 or readline.get_begidx() == 0:
        builtin_matches = [cmd for cmd in COMMANDS if cmd.startswith(text)]   
        path_matches = utils.get_all_executables_starting_with(text)
        # print(builtin_matches)
        # print(path_matches)
        matches = []
        seen = set()

        for m in builtin_matches + list(path_matches):
            if m not in seen:
                seen.add(m)
                matches.append(m)
        # print("Matches:", matches)
    else:
        matches = []   
    
    if state < len(matches):
        # add trailing space only if exactly one match
        if len(matches) == 1:
            return matches[state] + " "
        return matches[state] 


    return None


def call_executor(input_string, history, fresh_history): 
    # print("Input to executor:", input_string)
    input_string = ['tail', '--version']
    execution_response = execute_command.execute_command(input_string, history, fresh_history)
    # print("Execution response:", execution_response)
    return execution_response

def main():
    if 'libedit' in readline.__doc__:
        readline.parse_and_bind("bind ^I rl_complete")
    else:
        readline.parse_and_bind("tab: complete")

    readline.set_completer(custom_completer)    
    readline.set_completer_delims(' \t\n;') # Standard delimiters

    # TODO: Uncomment the code below to pass the first stage        
    history = [] 
    fresh_history = []
    utils.load_from_history(history)
    while(True):        
        full_input = input("$ ")            
        history.append(full_input)   
        fresh_history.append(full_input) 
        full_input_tokens = shlex.split(full_input)

        # print(full_input_tokens )   
        idx = None                
        
        for i, token in enumerate(full_input_tokens):
            if token in ('>', '>>', '1>', '1>>', '2>', '2>>'):
                idx = i           
                # print(f"Redirection operator '{token}' found at index {idx}")
                break
        if idx is not None: 
            execution_input = full_input_tokens[:idx]
            output_file = full_input_tokens[idx + 1]
            result = call_executor(execution_input, history, fresh_history) 
            if '>>' in full_input_tokens or '1>>' in full_input_tokens or '2>>' in full_input_tokens:
                with open(output_file, 'a') as f:                
                    if '2>>' in full_input_tokens:
                        if result.stderr:
                            f.write(result.stderr)     
                        if result.stdout:
                            print(result.stdout, end="")
                    else:          
                        if result.stdout:
                            f.write(result.stdout)         
                        if result.stderr: 
                            print(result.stderr, end="")
            else:                           
                with open(output_file, 'w') as f:                
                    if '2>' in full_input_tokens:
                        if result.stderr:
                            f.write(result.stderr)     
                        if result.stdout:
                            print(result.stdout, end="")
                    else:          
                        if result.stdout:
                            f.write(result.stdout)         
                        if result.stderr: 
                            print(result.stderr, end="")
       
        else:
            response = call_executor(full_input_tokens, history, fresh_history)            
            if response:
                print(response.stdout, end="")
                if response.stderr:
                    print(response.stderr, end="")
        
               


if __name__ == "__main__":
    main()
