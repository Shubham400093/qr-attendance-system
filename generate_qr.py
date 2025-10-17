import qrcode

name = input("Enter the name for QR code: ")
img = qrcode.make(name)
img.save(f"{name.replace(' ', '_')}.png")
print(f"QR code saved as {name.replace(' ', '_')}.png")
