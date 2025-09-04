import qrcode

# Ask user for input
data = input("Enter the text or URL to convert into QR code: ")

# Generate QR code
qr = qrcode.make(data)

# Save as image
qr.save("qrcode.png")

print("QR code saved as qrcode.png")
