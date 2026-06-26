#syntax
#string.endswith("value")

text = "python"
print(text.endswith("hon"))

#Account statement is pdf or not
file = "statement.pdf"
print(file.endswith(".pdf"))

#invoice is pdf or not
invoice = "invoice_2026.pdf"
print(invoice.endswith(".pdf"))

#image upload
photo = "selfie.jpg"
print(photo.endswith(".jpg"))

resume = "Resume.pdf"

if resume.endswith(".pdf"):
    print("Upload accepted")
else:
    print("Invalid file format")