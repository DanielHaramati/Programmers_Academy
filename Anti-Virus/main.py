import pathlib
from pathlib import Path
import os
import customtkinter as ctk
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

    try:
        entries = list(folder.iterdir())

    except (PermissionError, OSError) as e:
        print(f"Skipping {folder}: {e}")
        return files

    for f in entries:
        if f.is_symlink() or f.is_junction():
            continue  # skip shortcuts like "My Music"

        if f.is_dir():
            files.extend(list_directory_files(str(f.absolute())))

        if f.is_file() and not f.name.startswith("."):
            files.append(f)
            print(f.name)

    return files


def scan_file(filepath):
    with open(filepath, "rb") as f:
        files = {"file": (filepath.name, f)}
        upload_response = requests.post(
            upload_url, headers=HEADERS, files=files
        )  # I send the file(data) becuase I send data to the server

    upload_response.raise_for_status()
    analysis_id = upload_response.json()["data"]["id"]

    while True:
        time.sleep(15)  # I need to chek how many times does the api let me send it
        result_response = requests.get(
            f"{analysis_url}{analysis_id}", headers=HEADERS
        )  # I get response from the server
        result_response.raise_for_status()

        attributes = result_response.json()["data"]["attributes"]
        if attributes["status"] == "completed":
            return attributes["stats"]


def app():
    app = ctk.CTk()
    app.title("Anti-Virus Scanner")
    app.geometry("1000x800")
    label = ctk.CTkLabel(app, text="Hello World!", font=("Arial", 20))
    label.pack(pady=20)

    def say_bye():
        label.configure(text="Goodbye!")

    def say_hello():
        label.configure(text="Hello World!")

    btn1 = ctk.CTkButton(app, text="Say Hello", command=say_hello)
    btn1.pack(pady=5)

    btn2 = ctk.CTkButton(app, text="Say Goodbye", command=say_bye)
    btn2.pack(pady=5)
    app.mainloop()


if __name__ == "__main__":
    app()

    time.sleep(5)
    target_folder = r"C:\Users\danie\Documents\67"
    files_to_scan = list_directory_files(target_folder)

    for file_path in files_to_scan:
        print(f"Scanning {file_path.name}...")
        stats = scan_file(file_path)
        print(f"Result for {file_path.name}: {stats}\n")
