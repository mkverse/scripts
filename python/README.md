# Python Scripts

## Requirements

- Python 3.6 or higher
- Some scripts may have additional dependencies, listed per script below

Install dependencies with:
```bash
pip install -r requirements.txt
```

---

## Scripts

### `srt_merge.py`

> Merges SRT subtitle entries that share duplicate timestamps.

| | |
|---|---|
| **Dependencies** | None (standard library only) |
| **Python** | 3.6+ |

#### Usage

**Single file, with a new output file:**
```bash
python srt_merge.py input.srt output.srt
```

**Single file, in-place:**
```bash
python srt_merge.py input.srt
```

**Entire folder, in-place:**
```bash
python srt_merge.py /path/to/folder/*.srt
```

**Entire folder, safe output to a new folder:**
```bash
mkdir fixed
for f in /path/to/folder/*.srt; do
    python srt_merge.py "$f" "fixed/$(basename $f)"
done
```

