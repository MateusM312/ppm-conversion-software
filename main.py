from PIL import Image
import customtkinter
from customtkinter import filedialog

root = customtkinter.CTk()
root.geometry("400x450") # Tamanho da janela
root.title("PPM Converter") # Titulo da janela

image_label = customtkinter.CTkLabel(root, text="")
image_label.pack(pady=10)

def ppm_convert():
    filename = filedialog.askopenfilename() # pedindo para abrir PPM e colocando o endereço no filename

    with Image.open(str(filename)) as im: # usando PIL pra abrir o string filename 
        im.save("untitled.jpg") # salvando jpg

    my_image = customtkinter.CTkImage(light_image=Image.open("untitled.jpg"),size=(640/2, 480/2))
    image_label.configure(image=my_image)
    image_label.image = my_image

btn = customtkinter.CTkButton(root, text="Selecionar PPM", command=ppm_convert)
btn.pack(pady=50)

root.mainloop()