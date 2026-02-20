import os

path_history_file = os.environ.get(
    "HISTFILE",
    os.path.expanduser("~/.bash_history")
    )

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

def load_from_history(history):    
    # print("Loading from", path_history_file)
    if os.path.isfile(path_history_file):
        with open(path_history_file, 'r') as f:
            for line in f:
                stripped = line.strip()
                if stripped:   # Only true if not empty after stripping
                    history.append(stripped)

def save_to_history(history):
    write_to_history(path_history_file, history)