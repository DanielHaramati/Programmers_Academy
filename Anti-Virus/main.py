from tkinter import filedialog
import pathlib
from pathlib import Path
import os
import customtkinter as ctk
import time
from dotenv import load_dotenv
import requests
import threading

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


def scan_and_output(folder_path, on_result=None):
    """Scans every file. Calls on_result(file, result) after each one, so the GUI can show it right away."""
    files = list_directory_files(folder_path)
    results = []
    for file in files:
        try:
            result = scan_file(file)
        except Exception as e:  # network error, file too big, API limit...
            result = {"error": str(e)}
        results.append((file, result))
        if on_result:
            on_result(file, result)
    return results


def format_result(file, result):
    if "error" in result:
        return f"\n{file.name}\n  Error: {result['error']}\n"
    verdict = (
        "⚠️ DANGER"
        if result["malicious"] > 0
        else ("⚠️ suspicious" if result["suspicious"] > 0 else "✅ clean")
    )
    return (
        f"\n{file.name}  {verdict}\n"
        f"  malicious: {result['malicious']}, suspicious: {result['suspicious']}, "
        f"harmless: {result['harmless']}, undetected: {result['undetected']}\n"
    )


def app():
    app = ctk.CTk()
    app.title("Anti-Virus Scanner")
    app.geometry("1000x800")
    label = ctk.CTkLabel(app, text="Hello World!", font=("Arial", 20))
    label.pack(pady=20)

    textbox = ctk.CTkTextbox(app, width=600, height=400)
    textbox.pack(pady=20)
    textbox.insert("end", "Output\n")

    selected_folder = None
    results = []  # all scan results end up here

    def write(text):
        textbox.insert("end", text)
        textbox.see("end")

    def choose_folder():
        nonlocal selected_folder
        folder_path = filedialog.askdirectory(title="Select a Folder")
        if not folder_path:  # Cancel -> keep the old choice
            return
        selected_folder = folder_path
        textbox.delete("1.0", "end")
        write(f"Selected Folder:\n{folder_path}\n\nFiles inside:\n")
        for item in os.listdir(folder_path):
            write(f"- {item}\n")

    def show_result(file, result):
        # called from the background thread -> hand it to the main thread
        app.after(0, write, format_result(file, result))

    def worker(folder):
        all_results = scan_and_output(folder, on_result=show_result)
        app.after(0, scan_done, all_results)

    def scan_done(all_results):
        results.clear()
        results.extend(all_results)  # now available to any other function
        write(f"\nScan finished: {len(results)} files.\n")
        btn_scan.configure(state="normal")

    def scan_selected_folder():
        if not selected_folder:
            write("\nChoose a folder first.\n")
            return
        btn_scan.configure(state="disabled")
        write(f"\nScanning {selected_folder}...\n")
        threading.Thread(target=worker, args=(selected_folder,), daemon=True).start()

    btn_folder = ctk.CTkButton(app, text="Choose Folder", command=choose_folder)
    btn_folder.pack(pady=10)

    btn_scan = ctk.CTkButton(app, text="Scan Folder", command=scan_selected_folder)
    btn_scan.pack(pady=10)

    app.mainloop()


if __name__ == "__main__":
    app()
