import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import queue
import yt_dlp
import os
from pathlib import Path
import sys

__version__ = "1.1.0"

if getattr(sys, 'frozen', False):
    ROOT_DIR = Path(sys.executable).parent
else:
    ROOT_DIR = Path(__file__).resolve().parent.parent

OUTPUT_DIR = ROOT_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


class YTDownloaderApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(f"Hukam YT MP3 Downloader Pro v{__version__}")
        self.geometry("620x520")
        self.configure(bg="#2c3e50")

        self.ui_queue = queue.Queue()
        self.cancel_event = threading.Event()
        self.running = False
        self.custom_cookie_path = ""

        self._setup_ui()
        self._pump_ui_queue()

    def _setup_ui(self):
        main_frame = tk.Frame(self, bg="#2c3e50", padx=20, pady=20)
        main_frame.pack(fill="both", expand=True)

        lbl_title = tk.Label(main_frame, text=f"Hukam YT MP3 Downloader v{__version__}", font=("Segoe UI", 16, "bold"), bg="#2c3e50", fg="white")
        lbl_title.pack(pady=(0, 15))

        # URL Input
        frame_url = tk.Frame(main_frame, bg="#2c3e50")
        frame_url.pack(fill="x", pady=5)
        
        lbl_url = tk.Label(frame_url, text="YouTube URL(s) (one per line):", bg="#2c3e50", fg="white", font=("Segoe UI", 10))
        lbl_url.pack(anchor="w")

        self.txt_url = tk.Text(frame_url, height=3, font=("Segoe UI", 10))
        self.txt_url.pack(fill="x", pady=5)

        # Output Folder
        frame_out = tk.Frame(main_frame, bg="#2c3e50")
        frame_out.pack(fill="x", pady=5)
        
        lbl_out = tk.Label(frame_out, text="Output Directory:", bg="#2c3e50", fg="white", font=("Segoe UI", 10), width=15, anchor="w")
        lbl_out.pack(side="left")
        
        self.str_out = tk.StringVar(value=str(OUTPUT_DIR))
        self.entry_out = tk.Entry(frame_out, textvariable=self.str_out, font=("Segoe UI", 10), state="readonly", width=38)
        self.entry_out.pack(side="left", padx=5)
        
        btn_browse = tk.Button(frame_out, text="Browse", command=self.browse_folder)
        btn_browse.pack(side="left")

        # Cookies Option
        frame_cookie = tk.Frame(main_frame, bg="#2c3e50")
        frame_cookie.pack(fill="x", pady=5)

        lbl_cookie = tk.Label(frame_cookie, text="Cookies Source:", bg="#2c3e50", fg="white", font=("Segoe UI", 10), width=15, anchor="w")
        lbl_cookie.pack(side="left")

        cookie_options = ["None (Recommended)"]
        default_cookie_file = ROOT_DIR / "cookies.txt"
        if default_cookie_file.exists():
            cookie_options.append("cookies.txt (Local File)")
        cookie_options.extend(["Chrome", "Edge", "Firefox", "Brave", "Opera", "Custom File..."])

        self.str_cookie = tk.StringVar(value="None (Recommended)")
        self.combo_cookie = ttk.Combobox(
            frame_cookie,
            textvariable=self.str_cookie,
            values=cookie_options,
            state="readonly",
            width=22,
            font=("Segoe UI", 9)
        )
        self.combo_cookie.pack(side="left", padx=5)
        self.combo_cookie.bind("<<ComboboxSelected>>", self._on_cookie_selected)

        lbl_cookie_hint = tk.Label(frame_cookie, text="(Keep 'None' unless age-restricted)", bg="#2c3e50", fg="#bdc3c7", font=("Segoe UI", 8, "italic"))
        lbl_cookie_hint.pack(side="left")

        # Controls
        frame_ctrl = tk.Frame(main_frame, bg="#2c3e50")
        frame_ctrl.pack(fill="x", pady=10)

        self.btn_start = tk.Button(frame_ctrl, text="⬇️ START DOWNLOAD", font=("Segoe UI", 11, "bold"), bg="#27ae60", fg="white", command=self.start_download)
        self.btn_start.pack(side="left", fill="x", expand=True, padx=(0, 5))

        self.btn_cancel = tk.Button(frame_ctrl, text="■ STOP", font=("Segoe UI", 11, "bold"), bg="#c0392b", fg="white", state="disabled", command=self.stop_download)
        self.btn_cancel.pack(side="left", fill="x", expand=True, padx=(5, 0))

        # Progress and Log
        self.progress = ttk.Progressbar(main_frame, orient="horizontal", mode="determinate")
        self.progress.pack(fill="x", pady=(5, 5))

        self.log_box = tk.Text(main_frame, height=8, font=("Consolas", 9), bg="#1e272e", fg="#d2dae2")
        self.log_box.pack(fill="both", expand=True)

    def _on_cookie_selected(self, event=None):
        if self.str_cookie.get() == "Custom File...":
            path = filedialog.askopenfilename(
                title="Select Cookie File",
                filetypes=[("Text Files (*.txt)", "*.txt"), ("All Files (*.*)", "*.*")]
            )
            if path:
                self.custom_cookie_path = path
                self.str_cookie.set(f"File: {os.path.basename(path)}")
            else:
                self.str_cookie.set("None (Recommended)")

    def browse_folder(self):
        folder = filedialog.askdirectory(initialdir=self.str_out.get())
        if folder:
            self.str_out.set(folder)

    def log(self, message):
        self.ui_queue.put(("log", message))

    def _pump_ui_queue(self):
        try:
            while True:
                msg_type, data = self.ui_queue.get_nowait()
                if msg_type == "log":
                    self.log_box.insert(tk.END, data + "\n")
                    self.log_box.see(tk.END)
                elif msg_type == "progress":
                    self.progress["value"] = data
                elif msg_type == "finish":
                    self.btn_start.config(state="normal", text="⬇️ START DOWNLOAD", bg="#27ae60")
                    self.btn_cancel.config(state="disabled")
                    self.running = False
        except queue.Empty:
            pass
        finally:
            self.after(100, self._pump_ui_queue)

    def start_download(self):
        urls = self.txt_url.get("1.0", tk.END).strip().split('\n')
        urls = [u.strip() for u in urls if u.strip()]
        if not urls:
            messagebox.showwarning("Warning", "Please enter at least one YouTube URL.")
            return

        out_dir = self.str_out.get()
        if not os.path.exists(out_dir):
            os.makedirs(out_dir, exist_ok=True)

        cookie_sel = self.str_cookie.get()
        cookie_type = "none"
        cookie_source = None

        if "none" in cookie_sel.lower():
            cookie_type = "none"
        elif "cookies.txt" in cookie_sel:
            local_file = ROOT_DIR / "cookies.txt"
            if local_file.exists():
                cookie_type = "file"
                cookie_source = str(local_file)
        elif cookie_sel.startswith("File: ") and self.custom_cookie_path:
            cookie_type = "file"
            cookie_source = self.custom_cookie_path
        else:
            cookie_type = "browser"
            cookie_source = cookie_sel.strip().lower()

        self.running = True
        self.cancel_event.clear()
        self.btn_start.config(state="disabled", text="Downloading...", bg="#7f8c8d")
        self.btn_cancel.config(state="normal")
        self.log_box.delete("1.0", tk.END)
        self.progress["value"] = 0
        self.progress["maximum"] = len(urls)

        threading.Thread(target=self._download_thread, args=(urls, out_dir, cookie_type, cookie_source), daemon=True).start()

    def stop_download(self):
        if self.running:
            self.cancel_event.set()
            self.log("[!] Stop requested. Cancelling gracefully...")
            self.btn_cancel.config(state="disabled", text="Stopping...")

    def _download_thread(self, urls, out_dir, cookie_type="none", cookie_source=None):
        class YtLogger:
            def __init__(self, app):
                self.app = app
            def debug(self, msg): pass
            def warning(self, msg): self.app.log(f"WARN: {msg}")
            def error(self, msg): self.app.log(f"ERROR: {msg}")
            def info(self, msg):
                if not msg.startswith("[download]"):
                    self.app.log(msg)

        def progress_hook(d):
            if self.cancel_event.is_set():
                raise Exception("Download Cancelled by User")
            if d['status'] == 'downloading':
                p = d.get('_percent_str', '0%')
                s = d.get('_speed_str', 'N/A')
                self.log(f"Downloading: {p} at {s}")
            elif d['status'] == 'finished':
                self.log("Download finished, processing audio...")

        def get_ydl_opts(c_type, c_src):
            opts = {
                'format': 'bestaudio/best',
                'outtmpl': os.path.join(out_dir, '%(title)s.%(ext)s'),
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '320',
                }],
                'logger': YtLogger(self),
                'progress_hooks': [progress_hook],
                'noplaylist': True,
            }
            if c_type == "browser" and c_src:
                opts['cookiesfrombrowser'] = (c_src,)
            elif c_type == "file" and c_src:
                opts['cookiefile'] = c_src
            return opts

        cur_type = cookie_type
        cur_src = cookie_source

        try:
            for idx, url in enumerate(urls, 1):
                if self.cancel_event.is_set():
                    self.log("Aborted.")
                    break
                
                self.log(f"[*] Processing URL {idx}/{len(urls)}: {url}")
                
                for attempt in range(2):
                    try:
                        ydl_opts = get_ydl_opts(cur_type, cur_src)
                        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                            ydl.download([url])
                        self.log(f"[+] Successfully processed: {url}")
                        break
                    except Exception as e:
                        err_msg = str(e)
                        if "Download Cancelled" in err_msg:
                            raise e
                        
                        is_cookie_issue = cur_type != "none" and any(
                            keyword in err_msg.lower() for keyword in [
                                "cookie", "permission denied", "the page needs to be reloaded",
                                "database", "could not copy", "failed to load cookies"
                            ]
                        )
                        if is_cookie_issue:
                            self.log(f"[!] Cookie issue detected: {err_msg}")
                            self.log("[!] Automatically falling back to direct download without cookies...")
                            cur_type = "none"
                            cur_src = None
                            continue
                        else:
                            self.log(f"[-] Failed to download {url}: {err_msg}")
                            break
                
                self.ui_queue.put(("progress", idx))
        except Exception as e:
            self.log(f"Pipeline stopped: {e}")
        finally:
            self.ui_queue.put(("finish", None))
            self.log("[*] Task Completed.")


if __name__ == "__main__":
    app = YTDownloaderApp()
    app.mainloop()
