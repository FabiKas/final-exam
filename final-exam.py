class Person:
    def __init__(self, name):
        self.name = name
    
    def introduce(self):
        return print(f"Hi, I´m {self.name}.")
    
class Customer(Person):
    def __init__(self, name, address):
        super().__init__(name)
        self.address = address

    def place_order(self, item):
        return

class Driver(Person):
    def __init__(self, name, address, vehicle):
        super().__init__(name)
        super().__init__(address)
        self.vehicle = vehicle

    def deliver(self, order):
        order.status = "delivered"
        print(f"{self.name} is delivering {order.item} to {order.customer.name} using {self.vehicle}")

class DeliveryOrder:
    def __init__(self, customer, item, status = "preparing"):
        self.customer = customer
        self.item = item
        self.status = status

    def assign_driver(self, driver):
        return print(f"Driver: {driver.name}")
    
    def summary(self):
        return f"\nOrder Summary:\nItem: {self.item}\nCustomer: {self.customer.name}\nStatus: {self.status}."

customer1 = Customer(name = "Alice", address = "Somewhere over the Rainbow")
customer2 = Customer(name = "Bob", address = "Any place anywhere anytime")
driver1 = Driver(name = "David", address = "David", vehicle = "motorcycle")

customer1.introduce()
customer2.introduce()
driver1.introduce()

order1 = DeliveryOrder(customer1, item = "Laptop")
order2 = DeliveryOrder(customer2, item = "Headphones")

print(order1.summary())
order1.assign_driver(driver1)

print(order2.summary())
order1.assign_driver(driver1)

print()
driver1.deliver(order1)
driver1.deliver(order2)

print()
print("Final Stauts:")
print(f"Order for {order1.item} -> {order1.status}")
print(f"Order for {order2.item} -> {order2.status}")

