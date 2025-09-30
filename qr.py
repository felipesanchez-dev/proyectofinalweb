import qrcode

url = "https://felipesanchez-dev.github.io/proyectofinalweb"

# Ajustes del QR
qr = qrcode.QRCode(
    version=None,  # tamaño automático
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=10,
    border=4,
)
qr.add_data(url)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save("qr_proyectofinalweb.png")
print("QR guardado en qr_proyectofinalweb.png")
