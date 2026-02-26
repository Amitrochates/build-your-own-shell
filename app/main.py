from collections import deque
import shlex
import sys
import os
import subprocess
from pathlib import Path

from . import execute_command
from . import utils
from itertools import islice
import readline

def call_executor(input_string, history, fresh_history): 
    execution_response = execute_command.execute_command(input_string, history, fresh_history)
    return execution_response

def main():
    
    # TODO: Uncomment the code below to pass the first stage        
    history = [] 
    fresh_history = []
    utils.load_from_history(history)
    while(True):        
        full_input = input("$ ")        
        history.append(full_input)   
        fresh_history.append(full_input) 
        full_input_tokens = shlex.split(full_input)                   
        if '>' in full_input_tokens or '1>' in full_input_tokens or '2>' in full_input_tokens:
            idx = full_input_tokens.index('1>') if '1>' in full_input_tokens else full_input_tokens.index('2>') if '2>' in full_input_tokens else full_input_tokens.index('>')            
            execution_input = full_input_tokens[:idx]
            output_file = full_input_tokens[idx + 1]
            with open(output_file, 'w') as f:
                result = call_executor(execution_input, history, fresh_history) 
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
