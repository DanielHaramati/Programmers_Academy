import pathlib
from pathlib import Path
import os
import time
from dotenv import load_dotenv
import requests


load_dotenv()

API_KEY = os.getenv("virusTotalApiKey")
HEADERS = {"x-apikey": API_KEY}

upload_url = "https://www.virustotal.com/api/v3/files"
analysis_url = "https://www.virustotal.com/api/v3/analyses/"


def list_directory_files(folder_path: str) -> list[pathlib.Path]:
    if not isinstance(folder_path, str):
        raise TypeError("folder path must be string.")

    folder = Path(folder_path)

    files = []
    for f in folder.iterdir():
        if f.is_file() and not f.name.startswith('.'):
            files.append(f)
            print(f.name)

    return files



def scan_file(filepath):
    with open(filepath, 'rb') as f:
        files = {"file": (filepath.name, f)}
        upload_response = requests.post(upload_url, headers=HEADERS, files=files) # I send the file(data) becuase I send data to the server

    upload_response.raise_for_status()
    analysis_id = upload_response.json()["data"]["id"]

    while True: # I need to chek how many times does the api let me send it
        result_response = requests.get(f"{analysis_url}{analysis_id}", headers=HEADERS) # I get response from the server
        result_response.raise_for_status()

        attributes = result_response.json()["data"]["attributes"]
        if attributes["status"] == "completed":
            return attributes["stats"]




if __name__ == "__main__":
    target_folder = "/home/DanielHaramati/Programmers_Academy/Anti-Virus"
    files_to_scan = list_directory_files(target_folder)

    for file_path in files_to_scan:
        print(f"Scanning {file_path.name}...")
        stats = scan_file(file_path)
        print(f"Result for {file_path.name}: {stats}\n")