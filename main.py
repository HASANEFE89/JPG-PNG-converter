import sys
from converter import convert_image








def main():
    print("=== Image Converter (JPG <-> PNG) ===\n")

    
    input_path = input("Enter the input image path (e.g. photo.png): ").strip()
    output_path = input("Enter the output image path (e.g. photo.jpg): ").strip()

  



    if not (output_path.lower().endswith(".jpg") or
            output_path.lower().endswith(".jpeg") or
            output_path.lower().endswith(".png")):
        print("Error: Output file must end with .jpg, .jpeg, or .png")
        sys.exit(1)

  

    convert_image(input_path, output_path)





if __name__ == "__main__":
    main()