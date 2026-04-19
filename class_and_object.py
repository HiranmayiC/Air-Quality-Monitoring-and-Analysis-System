import datetime

class AirRecord:
    def __init__(self, location, pm25, pm10, co2):
        self.id = int(datetime.datetime.now().timestamp())
        self.location = location
        self.pm25 = pm25
        self.pm10 = pm10
        self.co2 = co2
        self.timestamp = str(datetime.datetime.now())

    def display(self):
        print(f"""
ID: {self.id}
Location: {self.location}
PM2.5: {self.pm25}
PM10: {self.pm10}
CO2: {self.co2}
Time: {self.timestamp}
""")

    def to_dict(self):
        return self.__dict__