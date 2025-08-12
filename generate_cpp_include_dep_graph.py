import os
import re
import sys

def find_includes(file_path):
    includes = []
    with open(file_path, 'r') as file:
        for line in file:
            match = re.match(r'^\s*#\s*include\s*[<"](.*)[>"]', line)
            if match:
                includes.append(match.group(1))
    return includes

def generate_dot(directory):
    dot_lines = []
    dot_lines.append("digraph G {")
    
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith('.cpp') or file.endswith('.h'):
                file_path = os.path.join(root, file)
                includes = find_includes(file_path)
                for include in includes:
                    dot_lines.append(f'    "{file}" -> "{include}";')
    
    dot_lines.append("}")
    return "\n".join(dot_lines)

if __name__ == "__main__":
    dot_content = generate_dot(sys.argv[1])
    
    with open("dependencies.dot", "w") as dot_file:
        dot_file.write(dot_content)

    print("Dot file generated: dependencies.dot")

