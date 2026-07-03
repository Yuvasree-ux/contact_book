import sys

class Contact:
    def __init__(self, name, phone, email, address):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address

    def update_details(self, name=None, phone=None, email=None, address=None):
        if name: self.name = name
        if phone: self.phone = phone
        if email: self.email = email
        if address: self.address = address


class ContactBook:
    def __init__(self):
        self.contacts = []

    def add_contact(self):
        print("\n--- Add New Contact ---")
        name = input("Enter Name: ").strip()
        if not name:
            print(" Name cannot be empty.")
            return
            
        phone = input("Enter Phone Number: ").strip()
        if not phone:
            print(" Phone number cannot be empty.")
            return
            
        email = input("Enter Email Address: ").strip()
        address = input("Enter Physical Address: ").strip()
        
        
        new_contact = Contact(name, phone, email, address)
        self.contacts.append(new_contact)
        print(f" Contact '{name}' added successfully!")

    def view_contacts(self):
        print("\n--- Contact List ---")
        if not self.contacts:
            print("Your contact book is empty.")
            return
            
        
        print(f"{'No.':<5}{'Name':<25}{'Phone Number':<15}")
        print("-" * 45)
        for index, contact in enumerate(self.contacts, 1):
            print(f"{index:<5}{contact.name:<25}{contact.phone:<15}")

    def search_contact(self):
        print("\n--- Search Contact ---")
        if not self.contacts:
            print("Your contact book is empty.")
            return
            
        query = input("Enter Name or Phone Number to search: ").lower().strip()
        results = []
        
        for contact in self.contacts:
            if query in contact.name.lower() or query in contact.phone:
                results.append(contact)
                
        if not results:
            print(" No contacts found matching that criteria.")
        else:
            print(f"\n Found {len(results)} match(es):")
            for c in results:
                print(f"\n🔹 Name: {c.name}\n   Phone: {c.phone}\n   Email: {c.email}\n   Address: {c.address}")

    def update_contact(self):
        print("\n--- Update Contact ---")
        if not self.contacts:
            print("Your contact book is empty.")
            return
            
        name_to_update = input("Enter the exact Name of the contact to update: ").strip()
        
        for contact in self.contacts:
            if contact.name.lower() == name_to_update.lower():
                print(f"\nFound contact. Current details:")
                print(f"Name: {contact.name} | Phone: {contact.phone} | Email: {contact.email} | Address: {contact.address}")
                print("(Press Enter to keep current detail unchanged)\n")
                
                new_name = input(f"New Name [{contact.name}]: ").strip() or contact.name
                new_phone = input(f"New Phone [{contact.phone}]: ").strip() or contact.phone
                new_email = input(f"New Email [{contact.email}]: ").strip() or contact.email
                new_address = input(f"New Address [{contact.address}]: ").strip() or contact.address
                
                contact.update_details(new_name, new_phone, new_email, new_address)
                print(" Contact updated successfully!")
                return
                
        print(" Contact not found.")

    def delete_contact(self):
        print("\n--- Delete Contact ---")
        if not self.contacts:
            print("Your contact book is empty.")
            return
            
        name_to_delete = input("Enter the exact Name of the contact to delete: ").strip()
        
        for contact in self.contacts:
            if contact.name.lower() == name_to_delete.lower():
                confirm = input(f"Are you sure you want to delete '{contact.name}'? (y/n): ").lower().strip()
                if confirm in ['y', 'yes']:
                    self.contacts.remove(contact)
                    print("️ Contact deleted successfully.")
                else:
                    print("Deletion canceled.")
                return
                
        print(" Contact not found.")


def main():
    book = ContactBook()
    
    while True:
        print("\n===============================")
        print("         CONTACT BOOK          ")
        print("===============================")
        print("1. Add New Contact")
        print("2. View Contact List")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        print("===============================")
        
        choice = input("Select an option (1-6): ").strip()
        
        if choice == '1':
            book.add_contact()
        elif choice == '2':
            book.view_contacts()
        elif choice == '3':
            book.search_contact()
        elif choice == '4':
            book.update_contact()
        elif choice == '5':
            book.delete_contact()
        elif choice == '6':
            print("\nThank you for using Contact Book. Goodbye!")
            sys.exit()
        else:
            print(" Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()
