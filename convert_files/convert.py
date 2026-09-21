import csv
import json
from datetime import datetime
from pathlib import Path 
from config.logging_config import Logger
from file_storage.storage_json import save
class Convert:
  def __init__(self,path_source,path_destintion):
    self.source=Path(path_source)
    self.destintion=Path(path_destintion)
    self.logger=Logger()
    self.list_csv=[]
  def run_convert(self):
    if self.source.exists():
      now=datetime.now()
      self.logger.convert.info("start read files")
      for file in self.source.rglob("*.csv"):
        with open(file,"r",encoding="utf-8") as f:
          read=csv.DictReader(f)
          for source in read:
            dict_source=dict(source)
            for key,value in dict_source.items():
              if value =="" or value == " ":
                dict_source[key]="N/A"
              item=self.check_type(value)
              dict_source[key]=item
            self.list_csv.append(dict_source)
      self.destintion.mkdir(exist_ok=True,parents=True)
      save(self.destintion/"storage_file.json",self.list_csv)
      self.logger.convert.info("finshed read and save in file_json")
      print("duration run program: ",datetime.now() - now)
  def check_type(self,type):
    try:
      source_type=int(type)
      return source_type
    except ValueError:
      pass
    try:
      source_type=float(type)
      return source_type
    except ValueError:
      pass
    return type