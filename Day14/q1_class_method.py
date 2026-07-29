# Class method is a method that is bound to the class and not the instance of the class. 
# It takes the class as its first argument (cls) and can access class variables and methods. 
# Class methods are defined using the @classmethod decorator.
# cls -- current class, It is used to access class variables and methods.
# self -- current object, used to access instance variables and methods.

class Product:

# Class variable 
    company_name = "QoutFlow Solutions"

    @classmethod
    def display_company(cls): # cls is a reference to the class itself, not an instance of the class
        print(cls.company_name)

# Call the class method without using class name
Product.display_company()

