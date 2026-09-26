from pathlib import Path 
import shutil
from config.logging_config import Logger
from datetime import datetime
from file_storage.storage_json import save,load
class Organizer:
  EXTENSION_MAP = {
      ".pdf": "folder_PDF",
      ".png": "folder_PNG",
      ".jpg": "folder_IMAGES",
      ".jpeg": "folder_IMAGES",
      ".txt": "folder_TXT",
      ".csv": "folder_CSV",
      ".json": "folder_JSON",
  }
  def __init__(self,source_path,destination_path):
    self.source=Path(source_path)
    self.destination=Path(destination_path)
    self.logger=Logger()
    self.EXTENSION_MAP=Organizer.EXTENSION_MAP
    self.file_counter={value:0 for value in set(self.EXTENSION_MAP.values())}
    self.file_counter["folder_OTHERS"]=0
    self.report_json=[]
    self.file_moved=0
    self.faild_moved=0
    self.save_json=save
    self.load_json=load
  def read_file(self):
    if self.source.is_dir():
      for file in self.source.rglob("*"):
        if not file.is_file():
          continue
        folder_name=self.check_extension(file)
        folder_path,folder_name=self.process_path_destination(folder_name)
        file=self.validation_file_name(folder_path,file)
        is_moved=self.moved_file(file,folder_path,folder_name)
        if is_moved:
          continue
      load_data_json=self.load_json()
      load_data_json.append(f"OPERATION ORGANIZER \npath source: {self.source} \npath_destination: {self.destination} \nfile_moved={self.file_moved} \nnumber failed move={self.faild_moved} \nDatetime: {datetime.now()}")
      self.save_json("folder_report/file_report.json",load_data_json)
  def check_extension(self,file):
    suffix=file.suffix.lower()
    folder_name=self.EXTENSION_MAP.get(suffix,"folder_OTHERS")
    return folder_name
  def process_path_destination(self,folder_name):
    folder_path=self.destination / folder_name
    folder_path.mkdir(exist_ok=True,parents=True)
    return folder_path,folder_name
  def validation_file_name(self,folder_path,file):
    counter=1
    target=Path(f"{folder_path}/{file.name}")
    while target.exists():
      name_filtration=Path(f"{file.parent}/{file.stem}({counter}){file.suffix}")
      check_file=Path(folder_path/name_filtration.name)
      if not check_file.exists():
        file=file.rename(name_filtration)
        print(f"file name {file.name} is change for {name_filtration.name}")
        return file
      counter += 1
    return file
  def moved_file(self,file,folder_path,folder_name):
    try:
      shutil.move(str(file),str(folder_path))
      self.file_counter[folder_name]=self.file_counter.get(folder_name,0) +1
      self.file_moved += 1
    except (PermissionError,OSError) as e:
      self.faild_moved += 1
      self.logger.organizer.error(f"Faild to move Error: {e} datetime: {datetime.now()} File: {file}")
      with open(folder_path/"files_error","a",encoding="utf-8") as f:
        f.write(f"Faild to move file: {file}")
      return True
  def print_data_report(self):
    print(f"{'='*5} ORGANIZER FILES {'='*5}")
    for file_name,count in self.file_counter.items():
      print(f"Count in {file_name}= {count}")
  def run_organizer(self):
    if self.source.exists():
      self.logger.organizer.info("start organizer files")
      self.read_file()
      self.print_data_report()
      self.logger.organizer.info("finshed organizer files")
    else:
      print("source is not folder")