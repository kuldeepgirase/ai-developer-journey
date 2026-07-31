from product import Products
from quotation import Quotation

p1 = Products("PVC Window", 10000)
p2 = Products("PVC Door", 12000)
p3 = Products("Glass Window", 17000)
p4 = Products("Sliding Window", 15000)

quotation = Quotation([p1, p2, p3, p4])

quotation.display_product()