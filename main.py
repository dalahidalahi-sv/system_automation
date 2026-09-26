from organizer_files.organizer import Organizer
from backup_files.backup import Backup
from convert_files.convert import Convert
from report_files.report import Report
import argparse

parser=argparse.ArgumentParser(
  description="system_automation"
)
subparsers=parser.add_subparsers(
  dest="command"
)

organizer=subparsers.add_parser(
  "organizer"
)
organizer.add_argument(
  "--source",
  type=str,
  required=True
)
organizer.add_argument(
  "--destination",
  type=str,
  required=True
)

backup=subparsers.add_parser(
  "backup"
)
backup.add_argument(
  "--source",
  type=str,
  required=True
)
backup.add_argument(
  "--destination",
  type=str,
  required=True
)
convert=subparsers.add_parser(
  "convert"
)
convert.add_argument(
  "--source",
  type=str,
  required=True
)
convert.add_argument(
  "--destination",
  type=str,
  required=True
)
report=subparsers.add_parser(
  "report"
)
report.add_argument(
  "--json",
  type=str,
  required=True,
  help="file json to create report aboute program working "
)
args=parser.parse_args()

if str(args.command).lower() == "organizer":
  organizer=Organizer(args.source,args.destination)
  organizer.run_organizer()
elif str(args.command).lower() == "backup":
  backup=Backup(args.source,args.destination)
  backup.run_backup()
elif str(args.command).lower() == "convert":
  convert=Convert(args.source,args.destination)
  convert.run_convert()
elif str(args.command).lower() == "report":
  report=Report(args.json)
  report.run_report()

