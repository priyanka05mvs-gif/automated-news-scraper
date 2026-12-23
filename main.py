
import subprocess
import sys

def run_script(script_name):
    print("\n" + "=" * 50)
    print("Running:", script_name)
    print("=" * 50)

    subprocess.run(
        [sys.executable, script_name],
        check=True
    )

try:
    # Step 1: Scrape Times of India
    run_script("toi_rss_scraper.py")

    # Step 2: Scrape Deccan Chronicle
    run_script("deccan_scraper.py")

    # Step 3: Insert both sources into MySQL
    run_script("combined_dbinsert.py")

    print("\nSUCCESS! All tasks completed.")

except subprocess.CalledProcessError as error:
    print("\nERROR: Process stopped.")
    print("Failed script:", error.cmd)

except FileNotFoundError as error:
    print("\nFile not found:", error)

