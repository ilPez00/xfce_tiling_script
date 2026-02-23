#!/usr/bin/env python3
import subprocess
import re
import sys

def run_command(command):
    try:
        result = subprocess.run(command, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"Error running command: {command}\n{e.stderr}")
        return None

def get_screen_geometry():
    # Get total screen dimensions minus some margin for panels
    # Simplified: Get full dimensions and subtract typical panel height
    output = run_command("xdpyinfo | grep dimensions")
    if not output: return 1920, 1040
    match = re.search(r"(\d+)x(\d+) pixels", output)
    if match:
        w, h = int(match.group(1)), int(match.group(2))
        return w, h - 40 # 40px margin for panel
    return 1920, 1040

def get_managed_windows():
    # Get all windows on the current workspace
    current_desktop = run_command("wmctrl -d | grep '*' | cut -d' ' -f1")
    all_windows = run_command(f"wmctrl -l -G -p")
    
    managed = []
    if all_windows:
        for line in all_windows.split('\n'):
            parts = line.split()
            if len(parts) < 8: continue
            
            win_id = parts[0]
            desktop = parts[1]
            x, y = int(parts[3]), int(parts[4])
            
            # Only current desktop and ignore negative coordinates (minimized/off-screen)
            if desktop == current_desktop and x >= 0:
                # Check class to ignore panel/desktop
                win_class = run_command(f"xprop -id {win_id} WM_CLASS")
                if win_class and not any(x in win_class.lower() for x in ["xfce4-panel", "xfdesktop"]):
                    managed.append(win_id)
    return managed

def tile_columns(windows, screen_w, screen_h):
    if not windows: return
    num_cols = 3
    col_w = screen_w // num_cols
    
    for i, win_id in enumerate(windows):
        col = min(i, num_cols - 1)
        row_height = screen_h
        y_offset = 0
        
        if i >= num_cols:
            extra = len(windows) - num_cols + 1
            row_height = screen_h // extra
            y_offset = (i - (num_cols - 1)) * row_height
            
        x = col * col_w
        run_command(f"wmctrl -i -r {win_id} -b remove,maximized_vert,maximized_horz")
        run_command(f"wmctrl -i -r {win_id} -e 0,{x},{y_offset + 30},{col_w - 4},{row_height - 34}")

def tile_66_33(windows, screen_w, screen_h):
    if not windows: return
    main_w = int(screen_w * 0.66)
    side_w = screen_w - main_w
    
    for i, win_id in enumerate(windows):
        run_command(f"wmctrl -i -r {win_id} -b remove,maximized_vert,maximized_horz")
        if i == 0:
            run_command(f"wmctrl -i -r {win_id} -e 0,0,30,{main_w - 4},{screen_h - 34}")
        else:
            stack_count = len(windows) - 1
            h = screen_h // stack_count
            y = (i - 1) * h
            run_command(f"wmctrl -i -r {win_id} -e 0,{main_w}, {y + 30}, {side_w - 4}, {h - 34}")

def tile_fibonacci(windows, screen_w, screen_h):
    if not windows: return
    
    x, y, w, h = 0, 30, screen_w, screen_h - 30
    
    for i, win_id in enumerate(windows):
        run_command(f"wmctrl -i -r {win_id} -b remove,maximized_vert,maximized_horz")
        
        if i == len(windows) - 1:
            run_command(f"wmctrl -i -r {win_id} -e 0,{x},{y},{w-4},{h-4}")
            break
            
        if i % 2 == 0: 
            split_w = int(w * 0.618)
            run_command(f"wmctrl -i -r {win_id} -e 0,{x},{y},{split_w-4},{h-4}")
            x += split_w
            w -= split_w
        else:
            split_h = int(h * 0.618)
            run_command(f"wmctrl -i -r {win_id} -e 0,{x},{y},{w-4},{split_h-4}")
            y += split_h
            h -= split_h

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: xfce-tiling.py [columns|66-33|fibonacci]")
        sys.exit(1)
        
    layout = sys.argv[1]
    sw, sh = get_screen_geometry()
    wins = get_managed_windows()
    
    if layout == "columns":
        tile_columns(wins, sw, sh)
    elif layout == "66-33":
        tile_66_33(wins, sw, sh)
    elif layout == "fibonacci":
        tile_fibonacci(wins, sw, sh)
