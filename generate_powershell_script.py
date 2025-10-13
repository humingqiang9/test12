import random
import string
import os

# Generate a random filename
random_filename = 'processes_' + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)) + '.txt'
bash_script_name = 'get_processes_' + ''.join(random.choices(string.ascii_lowercase + string.digits, k=6)) + '.sh'

# Full paths
script_path = os.path.join('/workspace/powershell_scripts', bash_script_name)
output_path = os.path.join('/workspace/powershell_scripts', random_filename)

# Content of the Bash script
bash_script_content = f'''#!/bin/bash

# Get the list of processes and export to a text file
ps aux > "{output_path}"
echo "Process list saved to $(pwd)/{random_filename}"
'''

# Write the Bash script to the file
with open(script_path, 'w') as f:
    f.write(bash_script_content)

print(f'Bash script created: {script_path}')
print(f'Will save process list to: {output_path}')