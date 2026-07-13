> [!NOTE]
> This repository is archived and no longer maintained.
> Its page-inspection concepts are being consolidated into [Website Change Monitor Lite](https://github.com/Mr-sanabi/website-change-monitor-lite), which is the maintained project for monitoring and analyzing web page content.

# Keyword Page Scanner

Keyword Page Scanner is a small Python CLI tool that scans webpages for specific keywords and exports matching results to a CSV file.

## Features

* Reads URLs from a text file.
* Reads keywords from a text file.
* Accepts input and output paths through CLI arguments.
* Fetches webpages using HTTP requests.
* Searches page HTML/text for keywords.
* Performs case-insensitive keyword matching.
* Records matched keywords and match count.
* Handles failed requests and broken URLs.
* Saves structured results to a CSV file.
* Generates a logging-based summary.
* Handles missing input files.
* Handles empty input files.

## Tech Stack

* Python
* requests
* argparse
* csv
* logging

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the scanner:

```bash
python src/main.py data/input_urls.txt data/keywords.txt data/output_matches.csv
```

Arguments:

* `urls_file` — path to a text file with URLs.
* `keywords_file` — path to a text file with keywords.
* `output_file` — path where the CSV results will be saved.

## Input Example

`data/input_urls.txt`

```text
https://example.com
https://github.com
https://www.python.org
https://this-domain-does-not-exist-12345.com
```

`data/keywords.txt`

```text
example
github
python
documentation
```

## Output Example

```csv
url,status,matched_keywords,match_count,error
https://example.com,ok,example;documentation,2,
https://github.com,ok,github;python;documentation,3,
https://www.python.org,ok,python;documentation,2,
https://this-domain-does-not-exist-12345.com,failed,,0,NameResolutionError...
```

## Example Summary

```text
Keyword Page Scanner summary
Checked pages: 4
Successful pages: 3
Failed pages: 1
Pages with matches: 3
Total keyword matches: 8
Output file: data/output_matches.csv
```

## Current Status

MVP completed.

The project can read URLs and keywords from text files, scan webpages for keyword matches, handle failed requests, export structured results to CSV, and generate a logging-based summary.

## Notes

This MVP searches inside raw page HTML/text using `response.text`.

It does not perform recursive crawling, advanced HTML cleaning, async requests, database storage, GUI output, scheduled monitoring, or AI summaries.

## Do Not Commit

Generated and temporary files should not be committed:

```text
data/output_matches.csv
data/empty_urls.txt
data/empty_keywords.txt
log.txt
```
