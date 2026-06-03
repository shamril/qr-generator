import qrcode


def generate_qr_code(link, file_name="qrcode.png"):
    """
    Generates a QR code from a given link and saves it as an image file.
    
    :param link: The URL or text you want to embed in the QR code.
    :param file_name: The output file name (default is 'qrcode.png').
    """
    
    # Initialize the QRCode object with custom parameters
    qr = qrcode.QRCode(
        version=1,  # Controls the size of the QR Code (1 to 40). 1 is 21x21 matrix.
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction (about 30% can be hidden/restored)
        box_size=10,  # Number of pixels for each "box" in the QR code
        border=4,  # Thickness of the border (minimum is 4)
    )
    
    # Add the link data to the QR code
    qr.add_data(link)
    qr.make(fit=True)
    
    # Create an image from the QR Code instance
    # You can change the fill_color and back_color to customize the look
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save the image to your local directory
    img.save(file_name)
    print(f"Success! QR code for '{link}' has been saved as '{file_name}'.")


if __name__ == "__main__":
    # Example usage:
    url_to_encode = input("Enter the link you want to convert to a QR code: ")
    output_filename = input("Enter the output file name (e.g., my_qr.png) or press Enter to use default: ")
    
    if output_filename.strip() == "":
        generate_qr_code(url_to_encode)
    else:
        # Ensure it ends with an image extension
        if not output_filename.endswith(('.png', '.jpg', '.jpeg')):
            output_filename += ".png"
        generate_qr_code(url_to_encode, output_filename)