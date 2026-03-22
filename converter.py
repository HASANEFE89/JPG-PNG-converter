from PIL import Image, UnidentifiedImageError
import os








def convert_image(input_path, output_path):
    





    
    if not os.path.exists(input_path):
        print(f"Error: Input file '{input_path}' was not found.")
        return False


   
    valid_extensions = (".jpg", ".jpeg", ".png")
    _, out_ext = os.path.splitext(output_path)

    if out_ext.lower() not in valid_extensions:
        print(f"Error: Unsupported output format '{out_ext}'. Use .jpg, .jpeg, or .png.")
        return False

    
    try:
        img = Image.open(input_path)
    except UnidentifiedImageError:
        print(f"Error: '{input_path}' is not a valid image file.")
        return False
    except OSError as e:
        print(f"Error: Could not open '{input_path}'. Details: {e}")
        return False

   




    if out_ext.lower() in (".jpg", ".jpeg"):
        img = img.convert("RGB")

   



    try:
        img.save(output_path)
    except OSError as e:
        print(f"Error: Could not save '{output_path}'. Details: {e}")
        return False




    print(f"Done! '{input_path}' -> '{output_path}'")
    return True
