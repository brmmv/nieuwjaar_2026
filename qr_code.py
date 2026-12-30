import qrcode

# Plak hier de link van jouw GitHub Pages website
url = "https://brmmv.github.io/nieuwjaar_2026/"

qr = qrcode.QRCode(version=1, box_size=10, border=4)
qr.add_data(url)
qr.make(fit=True)

afbeelding = qr.make_image(fill_color="black", back_color="white")
afbeelding.save("cadeau_qr.png")
print("QR-code is aangemaakt als cadeau_qr.png!")
