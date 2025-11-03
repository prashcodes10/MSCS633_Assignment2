import qrcode  # Library used to generate QR codes

def create_qr_code():
    
    # Prompt the user to type in a website or link
    user_url = input("Please enter a URL to generate a QR code: ").strip()
    
    # Checking if the user actually entered something
    if not user_url:
        print("No URL entered. Please run the program again and provide one.")
        return

    # Generating a QR code image from the given URL
    qr_image = qrcode.make(user_url)

    # Save the QR code as an image file
    file_name = "qrcode.png"
    qr_image.save(file_name)

    # Confirming that everything worked correctly
    print(f"QR code successfully created and saved as '{file_name}'.")
    print("You can open or share this image and scan it with your phone.")

# Running the main function when the script is executed
if __name__ == "__main__":
    create_qr_code()
