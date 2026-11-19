# Global counter to keep track of requisitions
requisition_counter = 1

def add_requisition():
    global requisition_counter
    
    print("Enter you information:")
    date = input("Date: ")
    staff_id = input("Staff ID: ")
    staff_name = input("Staff Name: ")
    
    # Generate Requisition ID: counter + 10000
    requisition_id = 10000 + requisition_counter
    requisition_counter += 1
    
    print(f"Requisition ID: {requisition_id}")
    print("Add items:")
    
    items = []
    total = 0.0
    
    # Loop to add multiple items
    while True:
        item_name = input("Item Name: ")
        
        # Taking price as a float, removing '$' if user accidentally typed it
        price_input = input("Item Price ($): ").replace('$', '')
        item_price = float(price_input)
        
        items.append({"name": item_name, "price": item_price})
        total += item_price 
        
        add_another = input("Add another item (yes/no): ").strip().lower()
        if add_another != 'yes':
            break
            
    if total.is_integer():
        print(f"Total: ${int(total)}")
    else:
        print(f"Total: ${total:.2f}")
    
    return date, staff_id, staff_name, requisition_id, items, total

def requisition_approval(total, staff_id, requisition_id):
    status = "Pending"
    approval_ref = "N/A"
    
    if total < 500:
        status = "Approved" 
        # Get the last 3 characters of the requisition ID as string
        req_id_str = str(requisition_id)
        approval_ref = staff_id + req_id_str[-3:]
    
    # Print the output as requested
    if total.is_integer():
        print(f"Total: ${int(total)}")
    else:
        print(f"Total: ${total:.2f}")
        
    print(f"Status: {status}")
    if status == "Approved":
        print(f"Approval Reference Number: {approval_ref}")
        
    return status, approval_ref

def display_requisitions(date, requisition_id, staff_id, staff_name, total, status, approval_ref):
    print("\nPrinting requisitions:")
    print(f"Date: {date}")
    print(f"Requisition ID: {requisition_id}")
    print(f"Staff ID: {staff_id}")
    print(f"Staff Name: {staff_name}")
    
    # Matching the exact output format requested ("Total $350" instead of "Total: $350")
    if total.is_integer():
        print(f"Total ${int(total)}")
    else:
        print(f"Total ${total:.2f}")
        
    print(f"Status: {status}")
    if status == "Approved":
        print(f"Approval Reference Number: {approval_ref}")

# --- Testing the functions ---
if __name__ == "__main__":
    # 1. Collect requisition details
    date, staff_id, staff_name, req_id, items, total = add_requisition()
    
    # 2. Get approval status and reference
    print("\n--- Approval Process ---")
    status, approval_ref = requisition_approval(total, staff_id, req_id)
    
    # 3. Display the final requisition details
    display_requisitions(date, req_id, staff_id, staff_name, total, status, approval_ref)
