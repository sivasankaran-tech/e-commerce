import urllib.request
import zipfile
import os
import shutil

url = "https://nodejs.org/dist/v22.14.0/node-v22.14.0-win-x64.zip"
zip_path = "node.zip"
final_path = "node-bin"

print("Downloading Node.js...")
try:
    urllib.request.urlretrieve(url, zip_path)
    print("Download completed. Extracting...")
    
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(".")
    print("Extraction completed.")
    
    # Clean up existing node-bin if any
    if os.path.exists(final_path):
        try:
            shutil.rmtree(final_path)
        except Exception as e:
            print(f"Could not remove existing {final_path}: {e}")
            
    os.rename("node-v22.14.0-win-x64", final_path)
    print("Renamed to node-bin.")
    
    if os.path.exists(zip_path):
        os.remove(zip_path)
    print("Success!")
except Exception as e:
    print(f"Error occurred: {e}")
