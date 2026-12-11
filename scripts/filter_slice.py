#!/usr/bin/env python3
"""Filter a Stapply per-ATS jobs CSV slice to US+remote rows, trimmed columns.

Streams row-by-row (never holds the file in memory). Writes gzipped output.

Usage: filter_slice.py <ats_name> <input.csv[.gz]> <output.csv.gz>
Filters: country_iso == US OR is_remote == true. Keeps the columns JobPond
actually uses. Drops rows with no title.
"""
import csv
import gzip
import sys


def main():
    ats = sys.argv[1]
    src = sys.argv[2]
    dst = sys.argv[3]

    col_order = ['global_id', 'url', 'title', 'company', 'ats_type', 'ats_id',
                 'location', 'country_iso', 'region', 'is_remote', 'salary_min',
                 'salary_max', 'salary_currency', 'salary_summary',
                 'employment_type', 'department', 'description', 'posted_at',
                 'requisition_id', 'apply_url', 'company_website',
                 'application_deadline', 'experience', 'workplace_type',
                 'locations', 'job_category', 'raw']

    opener = gzip.open if src.endswith('.gz') else open
    kept = [0]
    with opener(src, 'rt', encoding='utf-8', errors='replace') as f:
        reader = csv.DictReader(f)
        with gzip.open(dst, 'wt', encoding='utf-8', newline='') as out:
            writer = csv.DictWriter(out, fieldnames=col_order, extrasaction='ignore')
            writer.writeheader()
            for row in reader:
                title = (row.get('title') or '').strip()
                if not title:
                    continue
                iso = (row.get('country_iso') or '').strip().upper()
                remote = (row.get('is_remote') or '').strip().lower() in ('1', 'true', 'yes')
                if not (iso == 'US' or remote):
                    continue
                row['ats_type'] = ats
                writer.writerow(row)
                kept[0] += 1
    print(f'{ats}: kept {kept[0]} US/remote rows -> {dst}')


if __name__ == '__main__':
    main()