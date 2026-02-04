# Viewing Compressed Result Files

The experiment result files in this repository are compressed to reduce storage size and stay within GitHub limits.

## File Format
Files are compressed using **zstd** and end with `.zst`.

Example:
results.json.zst

## How to Decompress

### Linux / macOS
Install zstd if needed:
```
brew install zstd        # macOS
sudo apt install zstd    # Ubuntu/Debian
```

Decompress a file:
```
zstd -d results.json.zst
```

### Windows
1. Install **zstd** from the official releases page.
2. Use Command Prompt or PowerShell:
```
zstd -d results.json.zst
```

## Notes
- Decompression restores the original `.json` file exactly.
- The compressed files are only for storage efficiency; no data is altered.
- You can recompress using:
```
zstd -19 results.json
```
