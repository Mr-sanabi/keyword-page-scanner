import argparse
import logging
from storage import read_urls, read_keywords, save_results_csv
from scanner import fetch_page, scan_keywords, scan_page
from logger_config import setup_logging

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("urls_file")
    parser.add_argument("keywords_file")
    parser.add_argument("output_file")
    return parser.parse_args()


def main():
    setup_logging()
    logging.info("Keyword Page Scanner started")

    args = parse_args()
    try:
        urls = read_urls(args.urls_file)
    except FileNotFoundError:
        logging.error(f"URLs file not found: {args.urls_file}")
        return
    
    if not urls:
        logging.error(f"URLs file is empty or contains no URLs: {args.urls_file}")
        return

    try:
        keywords = read_keywords(args.keywords_file)
    except FileNotFoundError:
        logging.error(f"Keywords file not found: {args.keywords_file}")
        return

    if not keywords:
        logging.error(f"Keywords file is empty or contains no keywords: {args.keywords_file}")
        return
    
    results = []
    for url in urls:
        result = scan_page(url, keywords)
        results.append(result)

    failed_count = 0
    success_count = 0
    for result in results:
        if result["status"] == "failed":
            failed_count+=1
        else:
            success_count+=1

    total_matches = 0
    for result in results:
        total_matches += result["match_count"]

    matching_pages = 0 
    for result in results:
        if result["match_count"] > 0:
            matching_pages += 1


    summary = (
        "Keyword Page Scanner summary\n"
        f"Checked pages: {len(results)}\n"
        f"Successful pages: {success_count}\n"
        f"Failed pages: {failed_count}\n"
        f"Pages with matches: {matching_pages}\n"
        f"Total keyword matches: {total_matches}\n"
        )

    logging.info(summary)

    save_results_csv(args.output_file, results)


if __name__ == "__main__":
    main()