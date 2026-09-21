from pathlib import Path 
import shutil
from config.logging_config import Logger
from datetime import datetime

class Organizer:
  def __init__(self,source_path,destintion_path):
    self.source=Path(source_path)
    self.destintion=Path(destintion_path)
    self.logger=Logger()
  def run_organizer(self):
    if self.source.exists():
      self.logger.organizer.info("start organizer files")
      EXTENSION_MAP = {
      ".pdf": "folder_PDF",
      ".png": "folder_PNG",
      ".jpg": "folder_IMAGES",
      ".jpeg": "folder_IMAGES",
      ".txt": "folder_TXT",
      ".csv": "folder_CSV",
      ".json": "folder_JSON",
  }
      status={value:0 for value in set(EXTENSION_MAP.values())}
      status["folder_OTHERS"]=0
      if self.source.is_dir():
        for file in self.source.rglob("*"):
          if not file.is_file():
            continue 
          suffix=file.suffix.lower()
          folder_name=EXTENSION_MAP.get(suffix,"folder_OTHERS")
          folder_path=self.destintion / folder_name
          folder_path.mkdir(exist_ok=True,parents=True)
          counter=1
          target=Path(f"{folder_path}/{file.name}")
          while target.exists():
            moved_file=Path(f"{file.parent}/{file.stem}({counter}){file.suffix}")
            check_file=Path(folder_path / moved_file.name)
            if not check_file.exists():
              file=file.rename(moved_file)
              print(f"file name {file.name} is change for {moved_file.name}")
              break
            counter +=1
          try:
            shutil.move(str(file),str(folder_path))
            status[folder_name]=status.get(folder_name,0) +1
          except (PermissionError,OSError) as e:
            self.logger.organizer.error(f"Faild to move Error: {e} datetime: {datetime.now()} File: {file}")
            with open(folder_path/"files_error","a",encoding="utf-8") as f:
              f.write(f"Faild to move file: {file}")
            continue
      else:
        print("source is not folder")
      self.logger.organizer.info("finshed organizer files")
      print(f"{'='*5} ORGANIZER FILES {'='*5}")
      print(status)
      for folder_name,count in status.items():
        print(f"Count in {folder_name}= {count}")