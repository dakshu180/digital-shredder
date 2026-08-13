import os
import secrets
import threading
import customtkinter as ctk
from tkinter import filedialog, messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class DigitalShredderApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("OMEGA: DoD-Grade Digital Shredder")
        self.geometry("900x650")
        self.resizable(False, False)

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # --- HEADER ---
        header_frame = ctk.CTkFrame(self, fg_color="#161B22", height=80, corner_radius=0)
        header_frame.grid(row=0, column=0, sticky="ew")
        header_frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(header_frame, text="FORENSIC DATA DESTRUCTION ENGINE", font=ctk.CTkFont(size=20, weight="bold"), text_color="#DA3633").pack(pady=(20, 5))
        ctk.CTkLabel(header_frame, text="Warning: Files shredded by this utility are permanently destroyed and cannot be recovered.", font=ctk.CTkFont(size=11), text_color="#8B949E").pack(pady=(0, 20))

        # --- MAIN PANE ---
        main_pane = ctk.CTkFrame(self, fg_color="#0D1117")
        main_pane.grid(row=1, column=0, sticky="nsew", padx=20, pady=20)
        main_pane.grid_columnconfigure(0, weight=1)

        # File Selection
        ctk.CTkLabel(main_pane, text="Target File:", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=20, pady=(20, 5))
        
        file_frame = ctk.CTkFrame(main_pane, fg_color="transparent")
        file_frame.pack(fill="x", padx=20, pady=5)
        file_frame.grid_columnconfigure(0, weight=1)

        self.file_entry = ctk.CTkEntry(file_frame, placeholder_text="Select a file to permanently destroy...", height=40)
        self.file_entry.grid(row=0, column=0, sticky="ew", padx=(0, 10))

        btn_browse = ctk.CTkButton(file_frame, text="📁 Browse", width=100, height=40, fg_color="#21262D", hover_color="#30363D", command=self.browse_file)
        btn_browse.grid(row=0, column=1)

        # Shredding Standard Selection
        ctk.CTkLabel(main_pane, text="Sanitization Standard:", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=20, pady=(25, 5))
        
        self.mode_selector = ctk.CTkOptionMenu(
            main_pane, 
            values=[
                "1-Pass (Quick Zero Overwrite)", 
                "3-Pass (DoD 5220.22-M Standard)", 
                "7-Pass (Extreme Cryptographic Wipe)"
            ], 
            height=40, 
            fg_color="#21262D", 
            button_color="#30363D", 
            button_hover_color="#58A6FF"
        )
        self.mode_selector.set("3-Pass (DoD 5220.22-M Standard)")
        self.mode_selector.pack(fill="x", padx=20, pady=5)

        # Action Button
        self.btn_shred = ctk.CTkButton(main_pane, text="☢️ INITIATE SECURE SHRED", height=50, fg_color="#DA3633", hover_color="#B62324", font=ctk.CTkFont(size=16, weight="bold"), command=self.confirm_and_shred)
        self.btn_shred.pack(fill="x", padx=20, pady=(30, 15))

        # Progress & Console
        self.progress_bar = ctk.CTkProgressBar(main_pane, height=10, progress_color="#DA3633")
        self.progress_bar.set(0)
        self.progress_bar.pack(fill="x", padx=20, pady=10)

        self.console = ctk.CTkTextbox(main_pane, fg_color="#161B22", text_color="#C9D1D9", font=("Consolas", 12), border_width=1, border_color="#30363D")
        self.console.pack(fill="both", expand=True, padx=20, pady=(10, 20))
        self.console.insert("end", "> System ready. Waiting for target acquisition...\n")
        self.console.configure(state="disabled")

    def log(self, message):
        self.console.configure(state="normal")
        self.console.insert("end", message + "\n")
        self.console.see("end")
        self.console.configure(state="disabled")

    def browse_file(self):
        filepath = filedialog.askopenfilename(title="Select File to Shred")
        if filepath:
            self.file_entry.delete(0, 'end')
            self.file_entry.insert(0, filepath)

    def confirm_and_shred(self):
        target = self.file_entry.get().strip()
        if not target or not os.path.exists(target):
            messagebox.showerror("Error", "Please select a valid file.")
            return

        mode_str = self.mode_selector.get()
        if "1-Pass" in mode_str: passes = 1
        elif "3-Pass" in mode_str: passes = 3
        else: passes = 7

        confirm = messagebox.askyesno(
            "CRITICAL WARNING", 
            f"You are about to permanently destroy:\n\n{target}\n\nThis will physically overwrite the data {passes} times. It cannot be undone. Proceed?"
        )

        if not confirm: return

        self.btn_shred.configure(state="disabled")
        self.progress_bar.set(0)
        
        self.console.configure(state="normal")
        self.console.delete("0.0", "end")
        self.console.configure(state="disabled")
        
        self.log(f"> Target acquired: {target}")
        self.log(f"> Mode: {mode_str}")
        self.log("> Commencing cryptographic overwrite...")

        # Run shredder in background thread to keep UI responsive
        threading.Thread(target=self.execute_wipe, args=(target, passes), daemon=True).start()

    def execute_wipe(self, filepath, passes):
        try:
            file_size = os.path.getsize(filepath)
            chunk_size = 4 * 1024 * 1024  # 4MB chunks to handle large files efficiently

            with open(filepath, "r+b") as f:
                for p in range(1, passes + 1):
                    self.after(0, self.log, f"  [Pass {p}/{passes}] Overwriting physical sectors...")
                    
                    f.seek(0)
                    written = 0
                    
                    while written < file_size:
                        chunk = min(chunk_size, file_size - written)
                        
                        # DoD Logic: Pass 1 = Zeros, Pass 2 = Ones, Pass 3+ = Random Data
                        if p == 1 and passes > 1:
                            data = b'\x00' * chunk
                        elif p == 2 and passes > 1:
                            data = b'\xff' * chunk
                        else:
                            data = secrets.token_bytes(chunk)
                            
                        f.write(data)
                        written += chunk
                        
                        # Update progress bar
                        total_progress = ((p - 1) * file_size + written) / (passes * file_size)
                        self.after(0, self.progress_bar.set, total_progress)
                        
                    # Force the OS to write the buffer directly to the physical disk
                    f.flush()
                    os.fsync(f.fileno())

            self.after(0, self.log, "> Overwrite complete. Executing metadata destruction...")

            # Metadata Scrambling: Rename the file to a random cryptographic string to destroy the original filename in the Master File Table (MFT)
            dir_name = os.path.dirname(filepath)
            scrambled_name = os.path.join(dir_name, secrets.token_hex(16) + ".tmp")
            os.rename(filepath, scrambled_name)
            
            # Final deletion
            os.remove(scrambled_name)

            self.after(0, self.log, '-' * 60)
            self.after(0, self.log, "> 🟢 SUCCESS: File has been permanently eradicated.")
            self.after(0, lambda: messagebox.showinfo("Sanitization Complete", "Target file has been securely destroyed."))
            self.after(0, lambda: self.file_entry.delete(0, 'end'))

        except Exception as e:
            self.after(0, self.log, f"> 🔴 ERROR: Forensic wipe failed: {e}")
            self.after(0, lambda: messagebox.showerror("Wipe Failed", str(e)))
        finally:
            self.after(0, lambda: self.btn_shred.configure(state="normal"))
            self.after(0, self.progress_bar.set, 0)

if __name__ == "__main__":
    app = DigitalShredderApp()
    app.mainloop()