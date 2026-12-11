#!/usr/bin/env python3
"""Stream-filter Stapply jobs CSV from stdin -> gzipped US/remote rows to stdout file."""
import csv
import gzip
import sys

ats = sys.argv[1]
dst = sys.argv[2]
col_order = ['global_id', 'url', 'title', 'company', 'ats_type', 'ats_id',
             'location', 'country_iso', 'region', 'is_remote', 'salary_min',
             'salary_max', 'salary_currency', 'salary_summary',
             'employment_type', 'department', 'description', 'posted_at',
             'requisition_id', 'apply_url', 'company_website',
             'application_deadline', 'experience', 'workplace_type',
             'locations', 'job_category', 'raw']

kept = 0
with gzip.open(dst, 'wt', encoding='utf-8', newline='') as out:
    w = csv.DictWriter(out, fieldnames=col_order, extrasaction='ignore')
    w.writeheader()
    r = csv.DictReader(sys.stdin)
    for row in r:
        if not (row.get('title') or '').strip():
            continue
        iso = (row.get('country_iso') or '').strip().upper()
        remote = (row.get('is_remote') or '').strip().lower() in ('1', 'true', 'yes')
        if not (iso == 'US' or remote):
            continue
        row['ats_type'] = ats
        w.writerow(row)
        kept += 1
print(f'{ats}: kept {kept} US/remote rows -> {dst}')