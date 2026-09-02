import re
from pathlib import Path
from unittest import result    
 # set the knowledge path to the current working directory
print(f"Current working directory: {Path.cwd()}")

knowledge_path = Path.cwd() / "knowledge"

print(f"Knowledge path: {knowledge_path}")

#list all files in the knowledge path
if knowledge_path.exists() and knowledge_path.is_dir():
    files = sorted(knowledge_path.glob("*.txt")) # full path to the files
    #for  file in files[:20]:     # print the first 10 files
        #print(file) 
        #print(file.relative_to(knowledge_path)) # relative to knowledge path

#create list of all files in the knowledge path as function 
def get_knowledge_files()->list[str]:
    if knowledge_path.exists() and knowledge_path.is_dir():
        files = sorted(knowledge_path.glob("*.txt")) # full path to the files
       # return [file.relative_to(knowledge_path).name for file in files] # relative to knowledge path
        return files
    else:
        return []

print(f"Knowledge files: {get_knowledge_files()}")



# Pattern Searching 
#check if the pattern "Azure Storage" exists in the given text

pattern="Azure Storage"
rg = re.compile(pattern, re.IGNORECASE)
if rg.search("Azure storage is a cloud storage solution provided by Microsoft."):
    print(f"Pattern '{pattern}' found in the knowledge files.")
else:
    print(f"Pattern '{pattern}' not found in the knowledge files.")

# Read the content of the knowledge files and search for a specific given pattern

print("-------------------------")
def search_files(pattern:str)->list[str]:
    results=[] 
    files = get_knowledge_files()

    for file in files:
        
        text = file.read_text(encoding="utf-8")

        for line in text.splitlines():

            if pattern.lower() in line.lower():
                print(f"{file.name}: {line}")
                results.append(f"{file.name}: {line}")


    return results
                
                

            


#search_files("storage")


print("-------------------------")

