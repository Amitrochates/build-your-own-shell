import os
def check_executable(program):
    all_paths = os.environ.get('PATH').split(':')
    for path in all_paths: 
        full_path = os.path.join(path, program)
        if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
            return full_path
    return None
   
def do_cd(path): 
    if path.startswith('~'):
        path = os.path.expanduser(path)
    elif path.startswith('.'):
        path = os.path.abspath(path)  
    try:
        os.chdir(path)
    except FileNotFoundError:
        print("cd: " + path + ": No such file or directory")

def write_to_history(path_to_history, history):
    # print("Writing to", path_to_history)
    if not os.path.isfile(path_to_history):
        with open(path_to_history, 'w') as f:
            pass  # Create the file if it doesn't exist
    for command in history:
        with open(path_to_history, 'a') as f:
            f.write(command + '\n')