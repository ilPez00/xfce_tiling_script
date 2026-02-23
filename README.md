# XFCE Tiling Manager

A simple Python script to provide automatic window tiling for the XFCE desktop environment using `wmctrl`.

## Features

- **Three Columns**: Arranges windows into three equal vertical columns.
- **66/33 Layout**: One large main window (66% width) and others stacked on the right (33% width).
- **Fibonacci Spiral**: Arranges windows in a golden ratio spiral.

## Dependencies

- `python3`
- `wmctrl`
- `x11-utils` (for `xdpyinfo` and `xprop`)

## Installation

1. Clone this repository.
2. Ensure the script is executable:
   ```bash
   chmod +x xfce-tiling.py
   ```
3. (Optional) Link it to your `~/bin` or `/usr/local/bin`:
   ```bash
   ln -s $(pwd)/xfce-tiling.py ~/bin/xfce-tiling
   ```

## Usage

Run the script with one of the following arguments:

```bash
./xfce-tiling.py columns
./xfce-tiling.py 66-33
./xfce-tiling.py fibonacci
```

## Recommended XFCE Setup

Bind these commands to keyboard shortcuts in **Settings -> Keyboard -> Application Shortcuts**:

- `Super+1`: `/path/to/xfce-tiling.py columns`
- `Super+2`: `/path/to/xfce-tiling.py 66-33`
- `Super+3`: `/path/to/xfce-tiling.py fibonacci`
# xfce_tiling_script
