import tkinter as tk
from tkinter import messagebox, ttk

def calculate_rent():
    try:
        # Get values from input fields
        base_rent = float(entry_base_rent.get())
        utilities = float(entry_utilities.get())
        internet = float(entry_internet.get())
        other = float(entry_other.get())
        num_tenants = int(entry_tenants.get())

        # Calculate total rent
        total_rent = base_rent + utilities + internet + other

        # Calculate per-person cost
        if num_tenants > 0:
            per_person = total_rent / num_tenants
        else:
            raise ValueError("Number of tenants must be greater than 0")

        # Update result labels
        label_total_result.config(text=f"Total Rent: ₹{total_rent:,.2f}")
        label_per_person_result.config(text=f"Per Person: ₹{per_person:,.2f}")

    except ValueError as e:
        messagebox.showerror("Error", "Please enter valid numbers. " + str(e))

# Create main window
root = tk.Tk()
root.title("Rent Calculator")
root.geometry("450x400")
root.configure(bg="#e0f7fa")

# Style configuration
style = ttk.Style()
style.configure("TButton", font=("Helvetica", 12, "bold"), padding=10)
style.configure("TLabel", font=("Helvetica", 11), background="#e0f7fa")
style.configure("Header.TLabel", font=("Helvetica", 16, "bold"), background="#00796b", foreground="white")

# Header
header_frame = tk.Frame(root, bg="#00796b", pady=10)
header_frame.pack(fill="x")
tk.Label(header_frame, text="Rent Calculator", font=("Helvetica", 16, "bold"), bg="#00796b", fg="white").pack()

# Input frame with border
input_frame = tk.Frame(root, bg="#ffffff", bd=2, relief="groove")
input_frame.pack(padx=20, pady=20, fill="both")

# Input fields with grid layout
labels = ["Base Rent (₹):", "Utilities (₹):", "Internet (₹):", "Other Expenses (₹):", "Number of Tenants:"]
entries = []

for i, text in enumerate(labels):
    ttk.Label(input_frame, text=text).grid(row=i, column=0, padx=10, pady=5, sticky="e")
    entry = ttk.Entry(input_frame, width=20, font=("Helvetica", 11))
    entry.grid(row=i, column=1, padx=10, pady=5, sticky="w")
    entries.append(entry)

entry_base_rent, entry_utilities, entry_internet, entry_other, entry_tenants = entries

# Calculate button
ttk.Button(root, text="Calculate Rent", command=calculate_rent, style="TButton").pack(pady=10)

# Results frame with border
results_frame = tk.Frame(root, bg="#ffffff", bd=2, relief="groove")
results_frame.pack(padx=20, pady=10, fill="x")

# Result labels
label_total_result = ttk.Label(results_frame, text="Total Rent: ₹0.00", font=("Helvetica", 12, "bold"))
label_total_result.pack(pady=5)

label_per_person_result = ttk.Label(results_frame, text="Per Person: ₹0.00", font=("Helvetica", 12, "bold"))
label_per_person_result.pack(pady=5)

# Start the main loop
root.mainloop()