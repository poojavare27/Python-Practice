import qrcode

# Take input from the user
data = input("enter the text or URL: ").strip()

#take filename
filename = input("enter the fielname: ").strip()

#create Qr code
qr = qrcode.QRCode(
    box_size =10,
    border =4
)

#Add data
qr.add_data(data)


#generate QR code
qr.make(fit=True)

#create QR image
image = qr.make_image(
    fill_color = "black",
    back_color = "white"
)

#save iamge
image.save(filename)

print(f"QR code saved as {filename}")


