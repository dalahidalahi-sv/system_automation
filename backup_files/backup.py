from pathlib import Path 
import shutil
from config.logging_config import Logger
from datetime import datetime

class Backup:
  def __init__(self,source,destintion):
    self.source=Path(source)
    self.destintion=Path(destintion)
    self.logger=Logger()
  def run_backup(self):
    path_source=Path(self.source)
    path_destintion=Path(self.destintion)
    if self.source.exists():
      if datetime.fromtimestamp(self.source.stat().st_atime) < datetime.now():
        backup=Path(f"{self.destintion}/backup_{str(datetime.now().date())}")
        backup.mkdir(exist_ok=True,parents=True)
        copy_files=None
        self.logger.backup.info("Started backup files")
        for file in self.source.rglob("*"):
          try:
            if file.is_dir():
              continue
            path_file = file.relative_to(self.source)
            target = backup / path_file
            target.parent.mkdir(parents=True, exist_ok=True)
            copy_files=shutil.copy2(
              file,
              target
            )
          except ValueError as e:
            self.logger.backup.error(f"Error in path by relative_to tool: {e}")
            continue
          except FileNotFoundError as e:
            self.logger.backup.error(f"File Nort found {e}")
            continue
          except PermissionError as e:
            self.logger.backup.error(f"No Permission {e}")
            continue
          except OSError as e:
            self.logger.backup.error(e)
            continue
        print("="*5,"BACKUP FILES","="*5)
        print(f"operation backup is Successful PATH_FOLDER_BACKUP: {Path(copy_files).parent}")
      elif datetime.fromtimestamp(self.source.stat().st_atime) == datetime.now():
        self.logger.backup("backup is alrady exists")
    else:
      print("folder is not correct ")
    