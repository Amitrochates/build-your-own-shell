from collections import deque
import sys
import os
import subprocess
from pathlib import Path

from . import execute_command
from . import utils
from itertools import islice
import readline

def main():
    
    # TODO: Uncomment the code below to pass the first stage        
    history = [] 
    fresh_history = []
    utils.load_from_history(history)
    while(True):        
        full_input = input("$ ")        
        history.append(full_input)   
        fresh_history.append(full_input)      
        
        execution_response = execute_command.execute_command(full_input, history, fresh_history)
        if execution_response:
            sys.stdout.write(execution_response.stdout)
            sys.stderr.write(execution_response.stderr)
        else:            
            break       


if __name__ == "__main__":
    main()
