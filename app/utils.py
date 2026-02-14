import os
def check_executable(program):
    all_paths = os.environ.get('PATH').split(':')
    for path in all_paths: 
        full_path = os.path.join(path, program)
        if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
            return full_path
    return None
   