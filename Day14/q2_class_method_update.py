class Product:

    company_name = "QoutFlow"

    @classmethod
    def update_company_name(cls, new_name):
        # Update the class variable company_name with the new name
        cls.company_name = new_name
    @classmethod
    def display_company(cls):

        print(cls.company_name)

# Call the class method to change company name
Product.update_company_name("QoutFlow Solutions")

# Call the class method to display the updated company name
Product.display_company()