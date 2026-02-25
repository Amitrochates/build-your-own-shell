from collections import deque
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
        if full_input.find('>') != -1 or full_input.find('1>') != -1:
            if full_input.find('1>') != -1:
                parts = full_input.split('1>')
            else:
                parts = full_input.split('>')
            execution_input = parts[0].strip()
            output_file = parts[1].strip()
            with open(output_file, 'w') as f:
                result = call_executor(execution_input, history, fresh_history)
                if result:
                    f.write(result.stdout)         
        else:
            response = call_executor(full_input, history, fresh_history)
            if response:
                print(response.stdout, end="")
                if response.stderr:
                    print(response.stderr, end="")
        
               


if __name__ == "__main__":
    main()
