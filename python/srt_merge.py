#!/usr/bin/env python3
"""
srt_merge.py - Merge SRT subtitle entries with duplicate timestamps
Usage: python srt_merge.py input.srt [output.srt]
       python srt_merge.py *.srt  (processes multiple files in-place)
"""

import re
import sys
from pathlib import Path


def parse_srt(content):
    """Parse SRT content into a list of subtitle entries."""
    # Normalize line endings
    content = content.strip().replace('\r\n', '\n').replace('\r', '\n')
    
    # Split into blocks
    blocks = re.split(r'\n\n+', content)
    entries = []

    for block in blocks:
        lines = block.strip().split('\n')
        if len(lines) < 3:
            continue

        # Index line
        try:
            index = int(lines[0].strip())
        except ValueError:
            continue

        # Timestamp line
        timestamp_pattern = r'(\d{2}:\d{2}:\d{2},\d{3}) --> (\d{2}:\d{2}:\d{2},\d{3})'
        match = re.match(timestamp_pattern, lines[1].strip())
        if not match:
            continue

        start = match.group(1)
        end = match.group(2)
        text = '\n'.join(lines[2:]).strip()

        entries.append({
            'index': index,
            'start': start,
            'end': end,
            'text': text
        })

    return entries


def merge_entries(entries):
    """Merge entries that share the same start/end timestamps."""
    merged = {}
    order = []  # preserve order of first occurrence

    for entry in entries:
        key = (entry['start'], entry['end'])

        if key not in merged:
            merged[key] = {
                'start': entry['start'],
                'end': entry['end'],
                'texts': [entry['text']]
            }
            order.append(key)
        else:
            # Only add text if it's not already present
            if entry['text'] not in merged[key]['texts']:
                merged[key]['texts'].append(entry['text'])

    return [merged[key] for key in order]


def write_srt(merged_entries):
    """Convert merged entries back to SRT format."""
    lines = []
    for i, entry in enumerate(merged_entries, start=1):
        lines.append(str(i))
        lines.append(f"{entry['start']} --> {entry['end']}")
        lines.append('\n'.join(entry['texts']))
        lines.append('')  # blank line between entries

    return '\n'.join(lines).strip() + '\n'


def process_file(input_path, output_path=None):
    """Process a single SRT file."""
    input_path = Path(input_path)

    if not input_path.exists():
        print(f"  ERROR: File not found: {input_path}")
        return False

    try:
        content = input_path.read_text(encoding='utf-8-sig')  # handles BOM
    except UnicodeDecodeError:
        content = input_path.read_text(encoding='latin-1')

    entries = parse_srt(content)
    if not entries:
        print(f"  WARNING: No valid entries found in {input_path.name}")
        return False

    original_count = len(entries)
    merged_entries = merge_entries(entries)
    merged_count = len(merged_entries)
    duplicates = original_count - merged_count

    if duplicates == 0:
        print(f"  {input_path.name}: No duplicates found ({original_count} entries)")
    else:
        print(f"  {input_path.name}: Merged {duplicates} duplicate(s) "
              f"({original_count} -> {merged_count} entries)")

    output = write_srt(merged_entries)

    out_path = Path(output_path) if output_path else input_path
    out_path.write_text(output, encoding='utf-8')
    print(f"  Saved -> {out_path}")
    return True


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    args = sys.argv[1:]

    # Two args where second doesn't look like an srt glob = input + output
    if len(args) == 2 and not args[1].startswith('*') and args[0].endswith('.srt'):
        print(f"Processing: {args[0]} -> {args[1]}")
        process_file(args[0], args[1])
    else:
        # Process each file in-place
        from glob import glob
        files = []
        for arg in args:
            files.extend(glob(arg))

        if not files:
            print("No files matched.")
            sys.exit(1)

        print(f"Processing {len(files)} file(s)...\n")
        for f in files:
            process_file(f)

    print("\nDone.")


if __name__ == '__main__':
    main()
