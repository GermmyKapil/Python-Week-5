# Base class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def info(self):
        return f"{self.brand} {self.model}"

# Derived class
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model)  # Call parent constructor
        self.os = os
        self.storage = storage
        self.apps = []  # Encapsulation: apps list hidden inside the class

    # Method to install an app
    def install_app(self, app_name):
        self.apps.append(app_name)
        print(f"[OK] {app_name} installed on {self.model}.")

    # Method to list installed apps
    def list_apps(self):
        return f"[Apps] Installed apps on {self.model}: {', '.join(self.apps)}" if self.apps else "No apps installed yet."

    # Override info() to include more details
    def info(self):
        return f"{super().info()} | OS: {self.os}, Storage: {self.storage}GB"


# Creating smartphone objects
phone1 = Smartphone("Apple", "iPhone 15", "iOS", 256)
phone2 = Smartphone("Samsung", "Galaxy S24", "Android", 512)

# Using the methods
print(phone1.info())
phone1.install_app("WhatsApp")
phone1.install_app("Instagram")
print(phone1.list_apps())

print("\n---\n")

print(phone2.info())
phone2.install_app("TikTok")
print(phone2.list_apps())
