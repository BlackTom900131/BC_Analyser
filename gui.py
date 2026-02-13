import tkinter as tk
from tkinter import ttk, filedialog, scrolledtext, messagebox
from pathlib import Path
import pandas as pd
import re
from analysis import analyzeDataWithTarget
from getdata import getDataFromCSV


class AnalyzeDataGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Data Analysis Tool")
        self.root.geometry("900x700")
        self.data = None

        # Main frame
        main_frame = ttk.Frame(root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure grid weights
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(3, weight=1)

        # Title
        title_label = ttk.Label(main_frame, text="Data Analysis with Target", font=("Arial", 14, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=10)

        # Input Parameters Frame
        params_frame = ttk.LabelFrame(main_frame, text="Parameters", padding="10")
        params_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=10)
        params_frame.columnconfigure(1, weight=1)

        # Target
        ttk.Label(params_frame, text="Target:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        self.target_var = tk.StringVar(value="2")
        ttk.Entry(params_frame, textvariable=self.target_var, width=20).grid(row=0, column=1, sticky=tk.W, padx=5, pady=5)

        # Window Size
        ttk.Label(params_frame, text="Window Size:").grid(row=0, column=2, sticky=tk.W, padx=5, pady=5)
        self.window_size_var = tk.StringVar(value="20")
        ttk.Entry(params_frame, textvariable=self.window_size_var, width=20).grid(row=0, column=3, sticky=tk.W, padx=5, pady=5)

        # Success Percentage
        ttk.Label(params_frame, text="Success %:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        self.success_percent_var = tk.StringVar(value="80")
        ttk.Entry(params_frame, textvariable=self.success_percent_var, width=20).grid(row=1, column=1, sticky=tk.W, padx=5, pady=5)

        # Range Max Size
        ttk.Label(params_frame, text="Range Max:").grid(row=1, column=2, sticky=tk.W, padx=5, pady=5)
        self.range_max_var = tk.StringVar(value="100")
        ttk.Entry(params_frame, textvariable=self.range_max_var, width=20).grid(row=1, column=3, sticky=tk.W, padx=5, pady=5)

        # Range Mid Size
        ttk.Label(params_frame, text="Range Mid:").grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)
        self.range_mid_var = tk.StringVar(value="40")
        ttk.Entry(params_frame, textvariable=self.range_mid_var, width=20).grid(row=2, column=1, sticky=tk.W, padx=5, pady=5)

        # Range Min Size
        ttk.Label(params_frame, text="Range Min:").grid(row=2, column=2, sticky=tk.W, padx=5, pady=5)
        self.range_min_var = tk.StringVar(value="20")
        ttk.Entry(params_frame, textvariable=self.range_min_var, width=20).grid(row=2, column=3, sticky=tk.W, padx=5, pady=5)

        # Buttons Frame
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=10)

        ttk.Button(button_frame, text="Load CSV", command=self.load_csv).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Run Analysis", command=self.run_analysis).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clear Results", command=self.clear_results).pack(side=tk.LEFT, padx=5)

        # Status label
        self.status_var = tk.StringVar(value="Ready - Load a CSV file to start")
        status_label = ttk.Label(main_frame, textvariable=self.status_var, foreground="blue")
        status_label.grid(row=2, column=1, sticky=tk.E, padx=5)

        # Results Frame
        results_frame = ttk.LabelFrame(main_frame, text="Analysis Results", padding="10")
        results_frame.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)

        # Scrolled text widget for results
        self.results_text = scrolledtext.ScrolledText(results_frame, height=20, width=100, wrap=tk.WORD, font=("Courier", 10))
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure text tags for colored output
        self.results_text.tag_configure("red_bg", background="red", foreground="yellow")
        self.results_text.tag_configure("blue_bg", background="blue", foreground="yellow")

    def load_csv(self):
        """Load CSV file dialog"""
        file_path = filedialog.askopenfilename(
            initialdir=str(Path(__file__).parent / "CSVs"),
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if file_path:
            try:
                self.data = pd.read_csv(file_path)['bust'].tolist()
                self.status_var.set(f"Loaded: {Path(file_path).name} ({len(self.data)} rows)")
                self.results_text.delete(1.0, tk.END)
                self.results_text.insert(tk.END, f"Data loaded: {Path(file_path).name}\nTotal records: {len(self.data)}\n\nClick 'Run Analysis' to start...\n")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load file: {e}")
                self.status_var.set("Error loading file")

    def insert_colored_values(self, values, target):
        """Insert values with direct color tags (no ANSI parsing)"""
        for i, val in enumerate(values):
            if val < target:
                self.results_text.insert(tk.END, f" {val} ", "red_bg")
            else:
                self.results_text.insert(tk.END, f" {val} ", "blue_bg")
            if (i + 1) % 10 == 0:  # Newline every 10 values for readability
                self.results_text.insert(tk.END, "\n")

    def run_analysis(self):
        """Run the analysis"""
        if self.data is None:
            messagebox.showwarning("Warning", "Please load a CSV file first")
            return

        try:
            # Parse parameters
            target = float(self.target_var.get())
            window_size = int(self.window_size_var.get())
            success_percentage = float(self.success_percent_var.get())
            range_maxsize = int(self.range_max_var.get())
            range_midsize = int(self.range_mid_var.get())
            range_minsize = int(self.range_min_var.get())

            # Clear results
            self.results_text.delete(1.0, tk.END)
            self.status_var.set("Running analysis...")
            self.root.update()

            # Run analysis - now returns structured results
            results = analyzeDataWithTarget(
                self.data,
                target,
                window_size=window_size,
                success_percentage=success_percentage,
                range_maxsize=range_maxsize,
                range_midsize=range_midsize,
                range_minsize=range_minsize
            )

            # Display results
            self.results_text.insert(tk.END, f"Analysis Results:\n{'='*60}\n\n")
            
            for i, result in enumerate(results, 1):
                self.results_text.insert(tk.END, f"\nMatch #{result['counter']}\n")
                self.results_text.insert(tk.END, "="*60 + "\n")
                self.results_text.insert(tk.END, f"Percentage over threshold in last {range_maxsize}: {result['percentage100']:.2f}%\n")
                self.results_text.insert(tk.END, f"Percentage over threshold in last {range_midsize}: {result['percentage40']:.2f}%\n")
                self.results_text.insert(tk.END, f"Percentage over threshold in last {range_minsize}: {result['percentage20']:.2f}%\n")
                self.results_text.insert(tk.END, f"Percentage over threshold in last double window: {result['percentageDouble']:.2f}%\n")
                start_idx, end_idx = result['range_index']
                self.results_text.insert(tk.END, f"Range of last 100: {start_idx} to {end_idx}\n")
                
                self.results_text.insert(tk.END, f"\nCurrent window ({len(result['temp'])} values):\n")
                self.insert_colored_values(result['temp'], target)
                self.results_text.insert(tk.END, "\n\nValues in last 100:\n")
                self.insert_colored_values(result['temp100'], target)
                self.results_text.insert(tk.END, "\n" + "="*60 + "\n")
            
            self.status_var.set("Analysis completed successfully")

        except ValueError as e:
            messagebox.showerror("Input Error", f"Invalid parameter: {e}")
            self.status_var.set("Error - invalid parameters")
        except Exception as e:
            messagebox.showerror("Error", f"Analysis failed: {e}")
            self.status_var.set("Error running analysis")

    def clear_results(self):
        """Clear results text"""
        self.results_text.delete(1.0, tk.END)
        self.status_var.set("Results cleared")


if __name__ == "__main__":
    root = tk.Tk()
    app = AnalyzeDataGUI(root)
    root.mainloop()
