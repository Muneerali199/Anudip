from datetime import datetime
import random


class TemperatureReading:
    def __init__(self, location, temperature, unit='C'):
        self.timestamp = datetime.now()
        self.location = location
        self.temperature = temperature
        self.unit = unit

    def to_fahrenheit(self):
        if self.unit == 'C':
            return (self.temperature * 9/5) + 32
        return self.temperature

    def to_celsius(self):
        if self.unit == 'F':
            return (self.temperature - 32) * 5/9
        return self.temperature


class TemperatureMonitor:
    def __init__(self):
        self.readings = {}
        self.alerts = {}

    def add_reading(self, location, temperature, unit='C'):
        reading = TemperatureReading(location, temperature, unit)
        if location not in self.readings:
            self.readings[location] = []
        self.readings[location].append(reading)
        print(f"Reading added: {temperature}{unit} at {location}")
        
        temp_c = reading.to_celsius() if unit == 'F' else temperature
        if temp_c > 35:
            self.set_alert(location, "High temperature alert!")
        elif temp_c < 0:
            self.set_alert(location, "Low temperature alert!")

    def simulate_readings(self, location, num_readings=5):
        print(f"Simulating {num_readings} readings for {location}...")
        for _ in range(num_readings):
            temp = random.uniform(-5, 45)
            self.add_reading(location, temp, 'C')

    def get_current_temperature(self, location):
        if location in self.readings and self.readings[location]:
            return self.readings[location][-1]
        return None

    def show_location_temperatures(self, location):
        if location in self.readings:
            print(f"\n--- Temperature History: {location} ---")
            for r in self.readings[location]:
                print(f"{r.timestamp.strftime('%Y-%m-%d %H:%M:%S')}: {r.temperature:.2f}{r.unit}")
        else:
            print("No readings for this location!")

    def show_all_locations(self):
        print(f"\n{'Location':<20} {'Current Temp':<15} {'Unit':<6}")
        print("-" * 45)
        for location in self.readings:
            current = self.get_current_temperature(location)
            if current:
                print(f"{location:<20} {current.temperature:<15.2f} {current.unit:<6}")

    def calculate_statistics(self, location):
        if location in self.readings and self.readings[location]:
            temps = [r.temperature for r in self.readings[location]]
            print(f"\n--- Statistics: {location} ---")
            print(f"Average: {sum(temps)/len(temps):.2f}")
            print(f"Maximum: {max(temps):.2f}")
            print(f"Minimum: {min(temps):.2f}")
        else:
            print("No data available!")

    def set_alert(self, location, message):
        self.alerts[location] = message

    def show_alerts(self):
        if self.alerts:
            print("\n--- Active Alerts ---")
            for loc, msg in self.alerts.items():
                print(f"{loc}: {msg}")
        else:
            print("No active alerts!")

    def run(self):
        while True:
            print("\n=== Temperature Monitoring System ===")
            print("1. Add Reading")
            print("2. Simulate Readings")
            print("3. View Location History")
            print("4. View All Locations")
            print("5. Statistics")
            print("6. View Alerts")
            print("7. Exit")
            
            choice = input("Enter choice: ")
            
            if choice == '1':
                location = input("Enter location: ")
                try:
                    temp = float(input("Enter temperature: "))
                    unit = input("Unit (C/F): ").upper()
                    if unit not in ['C', 'F']:
                        unit = 'C'
                    self.add_reading(location, temp, unit)
                except ValueError:
                    print("Invalid temperature!")
            elif choice == '2':
                location = input("Enter location: ")
                try:
                    num = int(input("Number of readings: "))
                    self.simulate_readings(location, num)
                except ValueError:
                    print("Invalid input!")
            elif choice == '3':
                location = input("Enter location: ")
                self.show_location_temperatures(location)
            elif choice == '4':
                self.show_all_locations()
            elif choice == '5':
                location = input("Enter location: ")
                self.calculate_statistics(location)
            elif choice == '6':
                self.show_alerts()
            elif choice == '7':
                break
            else:
                print("Invalid choice!")


if __name__ == "__main__":
    monitor = TemperatureMonitor()
    monitor.run()
