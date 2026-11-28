import random 
from pathlib import Path 

path_file=Path(__file__).resolve().parent.parent
folder=path_file / "folder_files"
folder.mkdir(exist_ok=True)
choices_file=["txt","csv","json","PDF","PNG","JPG"]
def create_file(total):
  count_file=0
  for file in range(total):
    filename=folder / f"file_{file+1}.{random.choice(choices_file)}"
    with open(filename,"w",encoding="utf-8") as f:
      count_file +=1
  print(f"count file created {count_file}")


if "__main__" == __name__:
  TOTAL_FILE=100
  create_file(TOTAL_FILE)

