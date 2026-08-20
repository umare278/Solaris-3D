import subprocess
import time
import re
import sys

def main():
    print("Starting ssh tunnel...")
    process = subprocess.Popen(
        ["ssh", "-o", "StrictHostKeyChecking=no", "-R", "80:127.0.0.1:5000", "nokey@localhost.run"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=1
    )
    
    # Read stdout line by line
    tunnel_url = None
    start_time = time.time()
    
    while time.time() - start_time < 30:
        line = process.stdout.readline()
        if not line:
            # Check stderr too
            err_line = process.stderr.readline()
            if err_line:
                print(f"Stderr: {err_line.strip()}")
            time.sleep(0.1)
            continue
            
        print(f"Stdout: {line.strip()}")
        # Check if line contains .lhr.life
        match = re.search(r'(https://[a-zA-Z0-9-.]+\.lhr\.life)', line)
        if match:
            tunnel_url = match.group(1)
            print(f"FOUND TUNNEL URL: {tunnel_url}")
            with open("tunnel_url.txt", "w") as f:
                f.write(tunnel_url)
            break
            
    if tunnel_url:
        print("Success! Tunnel is up and running.")
        # Keep process running in background by entering a loop or returning
        # We will keep this script running so the tunnel doesn't die.
        try:
            while True:
                time.sleep(10)
        except KeyboardInterrupt:
            process.terminate()
    else:
        print("Failed to find tunnel URL in 30 seconds.")
        process.terminate()

if __name__ == "__main__":
    main()
