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
    COMMANDS = ['exit', 'history', 'execute', 'echo']
    buffer = readline.get_line_buffer()
    tokens = buffer.split()

    # If we're completing the first token → command completion
    if len(tokens) == 0 or readline.get_begidx() == 0:
        matches = [cmd + " " for cmd in COMMANDS if cmd.startswith(text)]   
    else:
        matches = []

    try:
        return matches[state]
    except IndexError:
        return None


def call_executor(input_string, history, fresh_history): 
    execution_response = execute_command.execute_command(input_string, history, fresh_history)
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
        # print(full_input+"...")    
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
