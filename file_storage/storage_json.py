import json 
from pathlib import Path

path_file=Path(__file__).resolve().parent.parent
folder_report=path_file/"folder_report"
folder_report.mkdir(exist_ok=True,parents=True)
path_file_report=Path(folder_report/"file_report.json")

def load():
  if path_file_report.exists():
    with open(path_file_report,"r",encoding="utf-8") as f:
      return json.load(f)
  else:
    return []

def save(file,data):
  with open(file,"w",encoding="utf-8") as f:
    json.dump(data,f,ensure_ascii=False,indent=4)