import csv
import json
import re
from datetime import datetime
from pathlib import Path 
from config.logging_config import Logger
from file_storage.storage_json import save,load
class Convert:
  def __init__(self,path_source,path_destination):
    self.source=Path(path_source)
    self.destination=Path(path_destination)
    self.logger=Logger()
    self.list_csv=[]
    self.save=save
    self.changed_origin_file=0
    self.save_json=save
    self.load_json=load
  def run_convert(self):
    if self.source.exists():
      self.logger.convert.info("start read files")
      self.read_folder_source()
      self.save_in_json()
      list_data_json=self.load_json()
      list_data_json.append(f"OPERATION CONVERT \npath source: {self.source} \npath_destination: {self.destination} \nfile changed origin={self.changed_origin_file} \ndatetime: {datetime.now()}")
      self.save_json("folder_report/file_report.json",list_data_json)
      self.logger.convert.info("finshed read and save in file_json")
  def save_in_json(self):
    self.destination.mkdir(exist_ok=True,parents=True)
    save(self.destination/"storage_file.json",self.list_csv)
  def dictionary_validation(self,dictionary_csv):
    for key,value in dictionary_csv.items():
      if re.match(r"\s*$",value):
        dictionary_csv[key]="N/A"
      item=self.check_type(value)
      dictionary_csv[key]=item
      self.list_csv.append(dictionary_csv)
      self.changed_origin_file +=1
  def read_folder_source(self):
    for file in self.source.rglob("*.csv"):
      data_file=self.read_file_csv(file)
      for value in data_file:
        dictionary_csv=dict(value)
        self.dictionary_validation(dictionary_csv)
  def read_file_csv(self,file):
    with open(file,"r",encoding="utf-8") as f:
      csv_readed_list=csv.DictReader(f)
      list_data_csv=[]
      for data_file in csv_readed_list:
        list_data_csv.append(data_file)
      return list_data_csv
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

