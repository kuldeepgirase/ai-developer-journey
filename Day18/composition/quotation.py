from address import Address

class Quotation:

    def __init__(self):
        self.address = Address(city= "Pune", state= "Maharashtra", country= "India" )

    def __str__(self):
            return f"{self.address}"