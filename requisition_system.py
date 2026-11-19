
class RequisitionSystem:

    def __init__(self):
        self.requisitions = []
        self.requisition_counter = 1

    # Method 1: Add a requisition
    def add_requisition(self):
        print("\nEnter your information:")

        date = input("Date: ")
        staff_id = input("Staff ID: ")
        staff_name = input("Staff Name: ")

        requisition_id = 10000 + self.requisition_counter
        self.requisition_counter += 1

        items = []
        total = 0.0

        print("\nAdd items:")

        while True:
            item_name = input("Item Name: ")
            item_price = float(input("Item Price ($): ").replace("$", ""))

            items.append({
                "name": item_name,
                "price": item_price
            })

            total += item_price

            add_another = input(
                "Add another item (yes/no): "
            ).strip().lower()

            if add_another != "yes":
                break

        # Check initial approval status
        if total < 500:
            status = "Approved"
            approval_ref = staff_id + str(requisition_id)[-3:]
        else:
            status = "Pending"
            approval_ref = "Not available"

        requisition = {
            "date": date,
            "staff_id": staff_id,
            "staff_name": staff_name,
            "requisition_id": requisition_id,
            "items": items,
            "total": total,
            "status": status,
            "approval_ref": approval_ref
        }

        self.requisitions.append(requisition)

        print(f"\nRequisition ID: {requisition_id}")
        print(f"Total: ${total:.2f}")
        print(f"Status: {status}")

    # Method 2: Manager approval or rejection
    def respond_to_requisition(self):
        pending = [
            req for req in self.requisitions
            if req["status"] == "Pending"
        ]

        if not pending:
            print("\nNo pending requisitions.")
            return

        for req in pending:
            print("\nPending requisition:")
            print("ID:", req["requisition_id"])
            print("Staff:", req["staff_name"])
            print("Total: $", req["total"])

            decision = input(
                "Approve or reject? (approved/not approved): "
            ).strip().lower()

            if decision == "approved":
                req["status"] = "Approved"
                req["approval_ref"] = (
                    req["staff_id"] + str(req["requisition_id"])[-3:]
                )
            elif decision == "not approved":
                req["status"] = "Not approved"
                req["approval_ref"] = "Not available"
            else:
                print("Invalid decision. Requisition remains pending.")

    # Method 3: Display all requisitions
    def display_requisitions(self):
        print("\n===== ALL REQUISITIONS =====")

        if not self.requisitions:
            print("No requisitions found.")
            return

        for req in self.requisitions:
            print("\nDate:", req["date"])
            print("Requisition ID:", req["requisition_id"])
            print("Staff ID:", req["staff_id"])
            print("Staff Name:", req["staff_name"])
            print(f"Total: ${req['total']:.2f}")
            print("Status:", req["status"])
            print("Approval Reference Number:", req["approval_ref"])

    # Method 4: Display statistics
    def display_statistics(self):
        total = len(self.requisitions)

        approved = sum(
            1 for req in self.requisitions
            if req["status"] == "Approved"
        )

        pending = sum(
            1 for req in self.requisitions
            if req["status"] == "Pending"
        )

        rejected = sum(
            1 for req in self.requisitions
            if req["status"] == "Not approved"
        )

        print("\n===== REQUISITION STATISTICS =====")
        print("Total requisitions submitted:", total)
        print("Approved requisitions:", approved)
        print("Pending requisitions:", pending)
        print("Not approved requisitions:", rejected)


# Main program
if __name__ == "__main__":

    system = RequisitionSystem()

    print("PURCHASE REQUISITION SYSTEM")

    # Submit five requisitions
    for i in range(5):
        print(f"\n--- Requisition {i + 1} of 5 ---")
        system.add_requisition()

    # Manager responds to pending requisitions
    system.respond_to_requisition()

    # Display all requisitions
    system.display_requisitions()

    # Display statistics
    system.display_statistics()
