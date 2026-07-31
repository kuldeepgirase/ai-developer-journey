class Address:

    def __init__(self, city, state, country):
        self.city = city
        self.state = state
        self.country = country

    def __str__(self):
                return f"City: {self.city}, State: {self.state} Country: {self.country}"