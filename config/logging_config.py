import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path 

class Logger:
  path_log=Path(__file__).resolve().parent.parent
  folder_log=path_log / "logs"
  folder_log.mkdir(exist_ok=True)
  file_log=folder_log /"app.log"
  def __init__(self):
    self.file=Logger.file_log
    self.organizer = logging.getLogger("organizer")
    self.backup = logging.getLogger("backup")
    self.convert = logging.getLogger("converter")
    self.report = logging.getLogger("report")
    self.create_logger()
  def create_logger(self):
    self.organizer.setLevel(logging.INFO)
    self.backup.setLevel(logging.INFO)
    self.convert.setLevel(logging.INFO)
    self.report.setLevel(logging.INFO)
    rotat_handler=RotatingFileHandler(
      self.file,
      maxBytes=1000000,
      backupCount=3,
      encoding="utf-8"
    )

    scrren_handler=logging.StreamHandler()
    format=logging.Formatter("%(asctime)s - %(levelname)s - %(lineno)s - %(message)s")

    rotat_handler.setFormatter(format)
    scrren_handler.setFormatter(format)

    self.check_handler(self.organizer,rotat_handler,scrren_handler)
    self.check_handler(self.backup,rotat_handler,scrren_handler)
    self.check_handler(self.convert,rotat_handler,scrren_handler)
    self.check_handler(self.report,rotat_handler,scrren_handler)


  def check_handler(self,logger,rotat_handler,scrren_handler):
    if not logger.handlers:
      logger.addHandler(rotat_handler)
      logger.addHandler(scrren_handler)