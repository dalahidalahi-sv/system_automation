from organizer_files.organizer import Organizer
from backup_files.backup import Backup
from convert_files.convert import Convert
from report_files.report import Report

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
  "--destintion",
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
  "--destintion",
  type=str,
  required=True
)
#backup.add_argument(
#  "--compression",
#  type=str,
#  required=False
#)
convert=subparsers.add_parser(
  "convert"
)
convert.add_argument(
  "--source",
  type=str,
  required=True
)
convert.add_argument(
  "--destintion",
  type=str,
  required=True
)
report=subparsers.add_parser(
  "report"
)
report.add_argument(
  "--json",
  type=str,
  required=True
)
args=parser.parse_args()

if str(args.command).lower() == "organizer":
  organizer=Organizer(args.source,args.destintion)
  organizer.run_organizer()
elif str(args.command).lower() == "backup":
  backup=Backup(args.source,args.destintion)
  backup.run_backup()
elif str(args.command).lower() == "convert":
  convert=Convert(args.source,args.destintion)
  convert.run_convert()
elif str(args.command).lower() == "report":
  report=Report(args.file_json)
  report.run_report()