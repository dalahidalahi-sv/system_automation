from pathlib import Path 
import shutil
from config.logging_config import Logger
from datetime import datetime
from file_storage.storage_json import save,load
class Backup:
  def __init__(self,source,destination):
    self.source=Path(source)
    self.destination=Path(destination)
    self.logger=Logger()
    self.file_moved=0
    self.faild_moved=0
    self.save_json=save
    self.load_json=load
  def run_backup(self):
    if self.source.exists():
      if datetime.fromtimestamp(self.source.stat().st_atime) < datetime.now():
      # using rglob to get all file from all places from source
        for file in self.source.rglob("*"):
          if file.is_dir():
            continue
          backup=self.create_name_backup()
          info_copy=self.move_file(backup,file)
          if info_copy == None:
            continue
          self.logger.backup.info("Started backup files")
        list_data_json=self.load_json()
        list_data_json.append(f"OPERATION Backup \npath source: {self.source} \npath_destination: {self.destination} \nfile_moved={self.file_moved} \nnumber failed move={self.faild_moved} \nDatetime: {datetime.now()}")
        self.save_json("folder_report/file_report.json",list_data_json)
        self.print_report_backup(info_copy)
      elif datetime.fromtimestamp(self.source.stat().st_atime) == datetime.now():
        self.logger.backup("backup is alrady exists")
    else:
      print(f"folder {self.source} is not correct ")
  def create_name_backup(self):
    folder_backup=Path(f"{self.destination}/backup_{str(datetime.now().date())}")
    folder_backup.mkdir(exist_ok=True,parents=True)
    return folder_backup
  def move_file(self,folder_backup,file):
    try:
      path_file = file.relative_to(self.source)
      target = folder_backup / path_file
      target.parent.mkdir(parents=True, exist_ok=True)
      #we are using copy2 for save modified file and date 
      info_copy=shutil.copy2(
        file,
        target
        )
      self.file_moved +=1
      return info_copy
    except ValueError as e:
      self.logger.backup.error(f"Error in path by relative_to tool: {e}")
      self.file_moved +=1
      return None
    except FileNotFoundError as e:
      self.logger.backup.error(f"File Nort found {e}")
      self.faild_move +=1
      return None
    except PermissionError as e:
      self.logger.backup.error(f"No Permission {e}")
      self.faild_move +=1
      return None
    except OSError as e:
      self.logger.backup.error(e)
      self.faild_move +=1
      return None
  def print_report_backup(self,info_copy=None):
    print("="*5,"BACKUP FILES","="*5)
    print(f"operation backup is Successful PATH_FOLDER_BACKUP: {Path(info_copy).parent}")