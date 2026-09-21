import json
from pathlib import Path 
from config.logging_config import Logger
from file_storage.storage_json import load
class Report:
  def __init__(self,file_json):
    self.file=Path(file_json)
    self.logger=Logger()
  def run_report(self):
    self.logger.report.info("start report")
    for file in self.file.rglob("*.json"):
      read=load(file)
      len_value=0
      value=0
      max_value=0
      for rows in read:
        key_list=list(rows.keys())
        try:
          source_value=float(rows[key_list[2]])
        except ValueError :
          self.logger.report.error(f"Faild change type value= {key_list[2]}")
          continue
        except IndexError as e:
          self.logger.report.error(f"Index out of range: {e}")
          continue
        except Exception as e:
          self.logger.report.error(e)
          continue
        len_value += 1
        value += source_value
        Average="U/N"
        try:
          max_value=max([
            float(row[key_list[3]]) 
            for row in read
          ])
        except TypeError as e:
          self.logger.report.error(e)
          continue
        except IndexError as e:
          self.logger.report.error(f"index out of range: {e}")
          continue
        except Exception as e:
          self.logger.report.error(e)
          continue
      print("="*5 ,"REPORT FILE","="*5)
      print("File name: ",file.name)
      print("count= ",len(read))
      if len_value != 0:
        Average=value / len_value
      print("Average= ",Average)
      print("max value= ",max_value)
      with open(self.file.parent/"summary.txt","a",encoding="utf-8") as f:
        f.write(f"file_name:{file.name},count={len(read)},Average={Average},max_value={max_value}\n")
    self.logger.report.info("finished report")