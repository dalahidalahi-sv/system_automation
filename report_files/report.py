import json
from pathlib import Path 
from config.logging_config import Logger
from file_storage.storage_json import load,PATH_FILE_REPORT
class Report:
  def __init__(self,file_json):
    self.file=Path(file_json)
    self.logger=Logger()
    self.load_json=load
  def run_report(self):
    if PATH_FILE_REPORT.exists():
      self.logger.report.info("start report")
      print("="*5,"WELCOM TO REPORT WORKING","="*5)
      list_working=self.load_json()
      for data in list_working:
        print(data)
        print("="*5)
    else:
      print("file report is not found")