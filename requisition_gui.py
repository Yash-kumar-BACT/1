import tkinter as tk
from tkinter import messagebox

class RequisitionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Requisition System")
        self.root.geometry("350x500")
        
        # Variables to keep track of items and IDs
        self.items = []
        self.total = 0.0
        self.requisition_counter = 1
        
        # --- Staff Info Fields ---
        tk.Label(root, text="Date:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
        self.entry_date = tk.Entry(root)
        self.entry_date.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(root, text="Staff ID:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.entry_staff_id = tk.Entry(root)
        self.entry_staff_id.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(root, text="Staff Name:").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.entry_staff_name = tk.Entry(root)
        self.entry_staff_name.grid(row=2, column=1, padx=5, pady=5)
        
        # --- Item Info Fields ---
        tk.Label(root, text="Item Name:").grid(row=3, column=0, sticky="e", padx=5, pady=5)
        self.entry_item_name = tk.Entry(root)
        self.entry_item_name.grid(row=3, column=1, padx=5, pady=5)
        
        tk.Label(root, text="Item Price:").grid(row=4, column=0, sticky="e", padx=5, pady=5)
        self.entry_item_price = tk.Entry(root)
        self.entry_item_price.grid(row=4, column=1, padx=5, pady=5)
        
        # --- Action Buttons ---
        self.btn_add = tk.Button(root, text="Add Item", command=self.add_item, width=15)
        self.btn_add.grid(row=5, column=0, columnspan=2, pady=5)
        
        self.btn_calc = tk.Button(root, text="Calculate Total", command=self.calc_total, width=15)
        self.btn_calc.grid(row=6, column=0, columnspan=2, pady=5)
        
        self.btn_check = tk.Button(root, text="Check Approval", command=self.check_approval, width=15)
        self.btn_check.grid(row=7, column=0, columnspan=2, pady=5)
        
        # --- Output Text Box ---
        self.output_text = tk.Text(root, height=12, width=40)
        self.output_text.grid(row=8, column=0, columnspan=2, padx=10, pady=10)
        
    def add_item(self):
        name = self.entry_item_name.get()
        price_str = self.entry_item_price.get().replace("$", "")
        
        if not name or not price_str:
            messagebox.showerror("Error", "Please fill both item name and price")
            return
            
        try:
            price = float(price_str)
            self.items.append((name, price))
            self.output_text.insert(tk.END, f"Added: {name} - ${price}\n")
            
            # Clear input fields for next item
            self.entry_item_name.delete(0, tk.END)
            self.entry_item_price.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid price (e.g., 200)")
            
    def calc_total(self):
        self.total = sum(item[1] for item in self.items)
        if self.total.is_integer():
            self.output_text.insert(tk.END, f"\nTotal: ${int(self.total)}\n")
        else:
            self.output_text.insert(tk.END, f"\nTotal: ${self.total:.2f}\n")
        
    def check_approval(self):
        staff_id = self.entry_staff_id.get()
        
        if not staff_id:
            messagebox.showerror("Error", "Staff ID is required to check approval")
            return
            
        # Generate ID
        req_id = 10000 + self.requisition_counter
        self.requisition_counter += 1
        
        status = "Pending"
        approval_ref = "N/A"
        
        # Approval logic
        if self.total < 500:
            status = "Approved"
            approval_ref = staff_id + str(req_id)[-3:]
            
        # Display output
        self.output_text.insert(tk.END, "\n--- Requisition Decision ---\n")
        self.output_text.insert(tk.END, f"Requisition ID: {req_id}\n")
        self.output_text.insert(tk.END, f"Status: {status}\n")
        if status == "Approved":
            self.output_text.insert(tk.END, f"Approval Reference Number: {approval_ref}\n")
        self.output_text.insert(tk.END, "----------------------------\n")
        
        # Reset items for next requisition
        self.items = []

if __name__ == "__main__":
    root = tk.Tk()
    app = RequisitionApp(root)
    root.mainloop()
