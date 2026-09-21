import json 
from pathlib import Path

def save(file,data):
  with open(file,"w",encoding="utf-8") as f:
    json.dump(data,f,ensure_ascii=False,indent=4)
def load(file):
  if Path(file).exists():
    with open(file,"r",encoding="utf-8") as f:
      return json.load(f)