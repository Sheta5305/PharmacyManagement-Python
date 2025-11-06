from datetime import datetime, timedelta
import random

# Product Management Class
class ProductManagement:
    def __init__(self):
        self.products = {}

    def add_product(self, name, price, stock, expiry_date):
        try:
            if expiry_date < datetime.now():

                raise ValueError(f"Product '{name}' cannot be added as it is already expired.")
            
            self.products[name] = {
                "price": price,
                "stock": stock,
                "last_updated": datetime.now(),
                "expiry_date": expiry_date
            }
            print(f"Product '{name}' added successfully")

        except ValueError as e:
            print(e)

    def remove_product(self, name):
        try:
            if name in self.products:
                del self.products[name]
                print(f"Product '{name}' removed successfully")

            else:
                raise KeyError(f"Product '{name}' not found.")
            
        except KeyError as e:
            print(e)

    def update_product(self, name, price=None, stock=None, expiry_date=None):
        try:
            if name in self.products:

                if price is not None:
                    self.products[name]["price"] = price

                if stock is not None:
                    self.products[name]["stock"] = stock

                if expiry_date is not None:
                    self.products[name]["expiry_date"] = expiry_date
                self.products[name]["last_updated"] = datetime.now()
                print(f"Product '{name}' updated successfully")
                
            else:
                raise KeyError(f"Product '{name}' not found.")
        except KeyError as e:
            print(e)

    def search_product(self, name):
        try:
            if name in self.products:
                product = self.products[name]
                print(f"Product: {name}, Price: Rs.{product['price']}, Stock: {product['stock']}, Expiry: {product['expiry_date']}")
            else:
                raise KeyError(f"Product '{name}' not found.")
        except KeyError as e:
            print(e)

    def show_expired_products(self):
        try:
            current_date = datetime.now()
            expired = [name for name, details in self.products.items() if details["expiry_date"] < current_date]
            if expired:
                print("Expired Products: ", expired)
                for name in expired:
                    del self.products[name]  # Automatically remove expired products
                    print(f"Product '{name}' removed due to expiry.")
            else:
                print("No expired products.")
        except Exception as e:
            print(f"An error occurred: {e}")

    def show_inventory(self):
        try:
            print("\n--- Inventory ---")
            for name, details in self.products.items():
                print(f"Product: {name}, Price: Rs.{details['price']}, Stock: {details['stock']}, Expiry: {details['expiry_date']}")

        except Exception as e:
            print(f"An error occurred: {e}")

    def refill_products(self):
        try:
            print("\n--- Products with Low Stock ---")
            for name, details in self.products.items():
                if details["stock"] < 10:
                    print(f"Product: {name}, Stock: {details['stock']}")
        except Exception as e:
            print(f"An error occurred: {e}")
                
    def generate_bill(self, product_name, quantity):
        try:
            if product_name in self.products:
                product = self.products[product_name]
                total_price = product['price'] * quantity
                print(f"Bill for '{product_name}' ({quantity} units): Rs.{total_price}")
                return {"product": product_name, "quantity": quantity, "total_price": total_price}
            
            else:
                raise KeyError(f"Product '{product_name}' not found.")
        except KeyError as e:
            print(e)
            return None

# Customer Management Class
class CustomerManagement:
    def __init__(self):
        self.customers = {}
        self.loyalty_points = {}

    def add_customer(self, name):
        try:
            self.customers[name] = {}
            print(f"Customer '{name}' added successfully")

        except Exception as e:
            print(f"An error occurred: {e}")

    def remove_customer(self, name):
        try:
            if name in self.customers:
                del self.customers[name]
                print(f"Customer '{name}' removed successfully")

            else:
                raise KeyError(f"Customer '{name}' not found.")
        except KeyError as e:
            print(e)
    
    def update_customer(self, name):
        try:
            if name in self.customers:
                loyalty_points = self.loyalty_points.get(name, 0)
                print(f"Customer '{name}' has {loyalty_points} loyalty points.")

            else:
                raise KeyError(f"Customer '{name}' not found.")
        except KeyError as e:
            print(e)
    
    def show_customers(self):
        try:
            print("\n--- Customers ---")
            for name in self.customers:
                points = self.loyalty_points.get(name, 0)
                print(f"Customer: {name}, Loyalty Points: {points}")

        except Exception as e:
            print(f"An error occurred: {e}")
    
    def add_loyalty_points(self, customer_name, amount_spent):
        try:
            points = int(amount_spent // 10)
            if customer_name in self.loyalty_points:
                self.loyalty_points[customer_name] += points

            else:
                self.loyalty_points[customer_name] = points
            print(f"{customer_name} earned {points} loyalty points. Total points: {self.loyalty_points[customer_name]}.")
        except Exception as e:
            print(f"An error occurred: {e}")

# Sales Management Class
class SalesManagement:
    def __init__(self, customer_management):
        self.sales = []
        self.customer_management = customer_management

    def show_sales(self):
        try:
            print("\n--- Sales Report ---")
            total_sales = 0 

            for sale in self.sales:
                print(f"Customer: {sale['customer']}, Product: {sale['product']}, Quantity: {sale['quantity']}, Total Price: Rs.{sale['total_price']}, Date: {sale['date']}")
                total_sales += sale['total_price']  # Add to total sales
            print(f"\nTotal Sales: Rs.{total_sales}")  # Display total sales

        except Exception as e:
            print(f"An error occurred while showing sales: {e}")

    def record_sale(self, customer_name, product_name, quantity, product_management):
        try:
            if product_name in product_management.products and product_management.products[product_name]["stock"] >= quantity:
                total_price = product_management.products[product_name]["price"] * quantity
                product_management.products[product_name]["stock"] -= quantity
                sale = {
                    "customer": customer_name,
                    "product": product_name,
                    "quantity": quantity,
                    "total_price": total_price,
                    "date": datetime.now()
                }

                self.sales.append(sale)
                print(f"Sale recorded: {quantity} of '{product_name}' sold to {customer_name} for Rs.{total_price}.")
                
                # Add loyalty points for the customer
                self.customer_management.add_loyalty_points(customer_name, total_price)

            else:
                raise ValueError(f"Not enough stock for '{product_name}'.")
            
        except ValueError as e:
            print(e)
        except Exception as e:
            print(f"An error occurred while recording the sale: {e}")


class SupplierManagement:
    def __init__(self):
        self.suppliers = {}
        self.supplier_bills = []
        self.notifications = []

    def add_supplier(self, name):
        try:
            self.suppliers[name] = {"products": [], "previous_stock": 0}
            print(f"Supplier '{name}' added successfully")
            
        except Exception as e:
            print(f"An error occurred: {e}")

    def refill_supplier_stock(self, supplier_name, product_management):
        try:
            if supplier_name in self.suppliers:
                print("\n--- Refilling from Low Stock Products ---")
                low_stock = []
                for name, details in product_management.products.items():
                    if details["stock"] < 10:
                        low_stock.append(name)
                print("Low stock products:", low_stock)

                total_bill = 0
                for product in low_stock:
                    quantity = int(input(f"How many units of '{product}' do you want to order from supplier? "))
                    total_price = product_management.products[product]["price"] * quantity
                    self.suppliers[supplier_name]["previous_stock"] += quantity
                    self.suppliers[supplier_name]["products"].append(product)  # Add product name to supplier's list
                    total_bill += total_price
                    print(f"{quantity} units of '{product}' added to supplier stock.")

                self.supplier_bills.append({
                    "supplier": supplier_name,
                    "products": low_stock,
                    "quantity": quantity,
                    "total_bill": total_bill,
                    "date": datetime.now()
                })
                print(f"Supplier '{supplier_name}' bill generated: Rs.{total_bill}")


                more_items = input("Do you want to add more items? (yes/no): ").strip().lower()
                if more_items == 'yes':
                    additional_product = input("Enter product name to add more items: ")
                    quantity = int(input(f"Enter quantity: "))
                    if additional_product in product_management.products:
                        total_price = product_management.products[additional_product]["price"] * quantity
                    else:
                        price = random.randint(90, 100)
                        expiry_date = datetime.now() + timedelta(days=365)
                        product_management.add_product(additional_product, price, quantity, expiry_date)
                        total_price = price * quantity
                    self.suppliers[supplier_name]["previous_stock"] += quantity
                    self.suppliers[supplier_name]["products"].append(additional_product)  # Add product name to supplier's list
                    total_bill += total_price
                    self.supplier_bills.append({
                        "supplier": supplier_name,
                        "products": [additional_product],
                        "quantity": quantity,
                        "total_bill": total_price,
                        "date": datetime.now()
                    })
                    print(f"Bill updated: Supplier '{supplier_name}' bill generated: Rs.{total_bill}")
                self.notifications.append(f"Products from {supplier_name} have arrived. Please check the inventory.")
            else:
                raise KeyError(f"Supplier '{supplier_name}' not found.")
        except KeyError as e:
            print(e)
        except Exception as e:
            print(f"An error occurred: {e}")
            

    def show_supplier_stock(self):
        try:
            print("\n--- Supplier Stock ---")
            for name, details in self.suppliers.items():
                products = details.get('products', [])  # Get the list of products or an empty list if not found
                if products:
                    print(f"Supplier: {name}, Products: {', '.join(products)}, Previous Stock: {details['previous_stock']}")
                else:
                    print(f"Supplier: {name}, Products: None, Previous Stock: {details['previous_stock']}")
        except Exception as e:
            print(f"An error occurred: {e}")

    def show_supplier_bills(self):
        try:
            print("\n--- Supplier Bills ---")
            for bill in self.supplier_bills:
                print(f"Supplier: {bill['supplier']}, Products: {', '.join(bill['products'])}, Total Bill: Rs.{bill['total_bill']}, Date: {bill['date']}")
        except Exception as e:
            print(f"An error occurred: {e}")

    def show_notifications(self, product_management):
        try:
            if self.notifications:
                for notification in self.notifications:
                    print(notification)
                response = input("Type 'ok' to refill low-stock products: ").strip().lower()
                if response == 'ok':
                    for bill in self.supplier_bills:
                        for product in bill["products"]:
                            if product in product_management.products:
                                product_management.products[product]["stock"] += bill["quantity"]
                                print(f"Refilled {bill['quantity']} units of '{product}' in inventory.")
                    self.notifications.clear()
                    print("Low-stock products refilled successfully")
            else:
                print("No new notifications.")
        except Exception as e:
            print(f"An error occurred: {e}")

# Main Shop Management System Class
class ShopManagementSystem:
    def __init__(self):
        self.product_management = ProductManagement()
        self.customer_management = CustomerManagement()
        self.sales_management = SalesManagement(self.customer_management)  # Pass customer_management here
        self.supplier_management = SupplierManagement()
        self.users = {'user1': '1234'}  # Predefined user credentials

    def login(self):
        try:
            user_id = input("Enter user ID: ").strip()
            password = input("Enter password: ").strip()
            
            if user_id in self.users and self.users[user_id] == password:
                print("Login successful")
                return True
            
            else:
                raise ValueError("Invalid user ID or password")
        except ValueError as e:
            print(e)
            return False

    def run(self):
        while True:
            print("\n--- Shop Management System ---")
            print("1. Login")
            choice = input("Enter choice (1): ").strip()
            
            if choice == '1':
                if self.login():
                    while True:
                        print("\n1. Products")
                        print("2. Sales")
                        print("3. Customers")
                        print("4. Suppliers")
                        print("5. Bill")
                        print("6. Notifications")
                        print("7. Exit")
                        menu_choice = input("Enter your choice: ").strip()

                        if menu_choice == '1':
                            self.product_management_menu()

                        elif menu_choice == '2':
                            self.sales_management.show_sales()

                        elif menu_choice == '3':
                            self.customer_management_menu()

                        elif menu_choice == '4':
                            self.supplier_management_menu()

                        elif menu_choice == '5':
                            self.bill_management_menu()

                        elif menu_choice == '6':
                            self.supplier_management.show_notifications(self.product_management)

                        elif menu_choice == '7':
                            print("Exiting...")
                            return
                        
                        else:
                            print("Invalid choice")
                else:
                    continue

    def product_management_menu(self):
        while True:
            print("\n1. Add Product")
            print("2. Remove Product")
            print("3. Search Product")
            print("4. Update Product")
            print("5. Show Expired Products")
            print("6. Show Inventory")
            print("7. Refill Products")
            print("8. Generate Bill")
            print("9. Back")
            product_choice = input("Enter your choice: ").strip()

            if product_choice == '1':
                name = input("Enter product name: ")
                price = float(input("Enter product price: "))
                stock = int(input("Enter product stock: "))
                expiry_date_str = input("Enter expiry date (YYYY-MM-DD): ")
                expiry_date = datetime.strptime(expiry_date_str, "%Y-%m-%d")
                self.product_management.add_product(name, price, stock, expiry_date)

            elif product_choice == '2':
                name = input("Enter product name to remove: ")
                self.product_management.remove_product(name)

            elif product_choice == '3':
                name = input("Enter product name to search: ")
                self.product_management.search_product(name)

            elif product_choice == '4':
                name = input("Enter product name to update: ")
                price = float(input("Enter new price (leave blank to skip): ") or -1)
                stock = int(input("Enter new stock (leave blank to skip): ") or -1)
                expiry_date_str = input("Enter new expiry date (leave blank to skip): ")
                expiry_date = datetime.strptime(expiry_date_str, "%Y-%m-%d") if expiry_date_str else None
                self.product_management.update_product(name, price if price != -1 else None, stock if stock != -1 else None, expiry_date)

            elif product_choice == '5':
                self.product_management.show_expired_products()

            elif product_choice == '6':
                self.product_management.show_inventory()

            elif product_choice == '7':
                self.product_management.refill_products()

            elif product_choice == '8':
                customer_name = input("Enter customer name: ")
                product_name = input("Enter product name: ")
                quantity = int(input("Enter quantity: "))
                bill = self.product_management.generate_bill(product_name, quantity)
                if bill:
                    if customer_name not in self.customer_management.customers:
                        self.customer_management.add_customer(customer_name)
                    self.sales_management.record_sale(customer_name, product_name, quantity, self.product_management)
            elif product_choice == '9':
                break
            else:
                print("Invalid choice")

    def customer_management_menu(self):
        while True:
            print("\n1. Add Customer")
            print("2. Remove Customer")
            print("3. Update Customer")
            print("4. Show Customers")
            print("5. Search Customer")
            print("6. Back")
            customer_choice = input("Enter your choice: ").strip()

            if customer_choice == '1':
                name = input("Enter customer name: ")
                self.customer_management.add_customer(name)

            elif customer_choice == '2':
                name = input("Enter customer name to remove: ")
                self.customer_management.remove_customer(name)

            elif customer_choice == '3':
                name = input("Enter customer name to update: ")
                self.customer_management.update_customer(name)

            elif customer_choice == '4':
                self.customer_management.show_customers()

            elif customer_choice == '5':
                name = input("Enter customer name to search: ")
                if name in self.customer_management.customers:
                    self.customer_management.update_customer(name)
                    print("-- Bills of "+name+" --")
                    for bill in self.sales_management.sales:
                        if bill['customer'] == name:
                            print(f"Customer: {name}, Product: {bill['product']}, Quantity: {bill['quantity']}, Total Price: Rs.{bill['total_price']}, Date: {bill['date']}")
                else:
                    print(f"Customer '{name}' not found.")
            elif customer_choice == '6':
                break
            else:
                print("Invalid choice")

    def supplier_management_menu(self):
        while True:
            print("\n1. Add Supplier")
            print("2. Refill Supplier Stock")
            print("3. Show Supplier Stock")
            print("4. Back")
            supplier_choice = input("Enter your choice: ").strip()

            if supplier_choice == '1':
                name = input("Enter supplier name: ")
                self.supplier_management.add_supplier(name)

            elif supplier_choice == '2':
                supplier_name = input("Enter supplier name to refill: ")
                self.supplier_management.refill_supplier_stock(supplier_name, self.product_management)

            elif supplier_choice == '3':
                self.supplier_management.show_supplier_stock()

            elif supplier_choice == '4':
                break

            else:
                print("Invalid choice")

    def bill_management_menu(self):
        while True:
            print("\n1. Show Customer Bills")
            print("2. Show Supplier Bills")
            print("3. Back")
            bill_choice = input("Enter your choice: ").strip()

            if bill_choice == '1':
                print("\n--- Customer Bills ---")
                for bill in self.sales_management.sales:
                    print(f"Customer: {bill['customer']}, Product: {bill['product']}, Quantity: {bill['quantity']}, Total Price: Rs.{bill['total_price']}, Date: {bill['date']}")

            elif bill_choice == '2':
                self.supplier_management.show_supplier_bills()

            elif bill_choice == '3':
                break

            else:
                print("Invalid choice")

if __name__ == "__main__":
    system = ShopManagementSystem()
    system.run() 