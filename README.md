# log-error-analyzer

Fast Python CLI utility to scan application log files, filter ERROR and WARNING entries, and generate summary reports.

## Usage

python analyzer.py app.log -l ERROR WARNING

## Options

- `-l`, `--levels`: Log levels to filter (default: `ERROR WARNING`)
- `--json`: Print the report output in JSON format
