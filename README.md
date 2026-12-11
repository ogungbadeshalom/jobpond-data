# JobPond Dataset

Free weekly pipeline that takes the **Stapply 9M-job CC0 public dataset**
(https://github.com/kalil0321/ats-scrapers), filters it to **US + remote rows only**,
and publishes the trimmed slices as GitHub Release assets — so the $4 VPS
(2.4GB free disk) never has to touch the ~36GB raw dataset.

## How it works

```
Stapply storage (per-ATS CSV slices, up to 6.2GB each)
  → GitHub Actions (weekly, free 2,000 min/mo, 14GB runner):
      stream-download → keep country_iso==US OR is_remote==true → trim columns
      → publish as Release asset (small, a few MB)
  → JobPond VPS: script/ingest-dataset.sh pulls assets → script/load-dataset.mjs
      upserts into the pool (batched, streamed, deduped)
```

## Releases

Each weekly run publishes `data-YYYY-MM-DD` with one asset per ATS slice:
`<ats>.csv.gz` + `manifest.json` (source manifest for provenance).

## Files

- `.github/workflows/build-dataset.yml` — weekly builder (Mon 03:00 UTC, manual
  dispatch too)
- `scripts/filter_slice.py` — filter a saved slice
- `scripts/stream_filter.py` — filter a slice from stdin (for the 6.2GB workday
  file, never saved raw)
- VPS side lives in `/root/jobpond/script/ingest-dataset.sh` + `load-dataset.mjs`

## Legal

Data is CC0 (public domain) per the Stapply manifest. Job URLs always link back
to the original posting.