import stat
import os
from pathlib import Path
def walktree(top,executable_paths, callback):
    '''recursively descend the directory tree rooted at top,
       calling the callback function for each regular file'''

    for f in os.listdir(top):
    # f = os.listdir(top)[0]   
        pathname = os.path.join(top, f)
        mode = os.lstat(pathname).st_mode

        if stat.S_ISDIR(mode):
            # It's a directory, recurse into it
            walktree(pathname, callback)
        elif stat.S_ISREG(mode):
            # It's a file, call the callback function
            callback(pathname, executable_paths)
        # else:
        #     # Unknown file type, print a message
        #     print('Skipping %s' % pathname)

def visitfile(file, executable_paths):
    
    stats = Path(file).stat()
    filemode = stats.st_mode
    is_executable = filemode & stat.S_IXUSR != 0
    # filemode = os.stat(file).st_mode
    # file_permission = (filemode &)

    # print('visiting', file)
    # print('filename', file.split('/')[-1])
    # # print(file_permission)
    # print('executable by owner?',  is_executable)
    if(is_executable):
        executable_paths.append(file)



def traverse_path(path):
    executable_paths = []
    path_list = path.split(':')  
    for path in path_list:
       walktree(path, executable_paths, visitfile)
    return executable_paths