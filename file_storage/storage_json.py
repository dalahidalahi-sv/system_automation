import json 
from pathlib import Path

PATH_FILE=Path(__file__).resolve().parent.parent
FOLDER_REPORT=PATH_FILE/"folder_report"
FOLDER_REPORT.mkdir(exist_ok=True,parents=True)
PATH_FILE_REPORT=Path(FOLDER_REPORT/"file_report.json")

def load():
  if PATH_FILE_REPORT.exists():
    with open(PATH_FILE_REPORT,"r",encoding="utf-8") as f:
      return json.load(f)
  else:
    return []

def save(file,data):
  with open(file,"w",encoding="utf-8") as f:
    json.dump(data,f,ensure_ascii=False,indent=4)