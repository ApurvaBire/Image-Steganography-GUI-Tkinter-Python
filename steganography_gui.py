import tkinter
print("Tkinter is available!!")
from tkinter import *
import tkinter.filedialog
from tkinter import messagebox
from PIL import ImageTk
from PIL import Image
from io import BytesIO
import  os
class IMG_Stegno:
    def main(self, root):
        self.root = root
        root.title('Image Steganography_Apurva Bire')
        root.geometry('600x600')
        root.resizable(False, False)
        root.config(bg='#D8BFD8')

        frame = Frame(root, bg='#D8BFD8')
        frame.pack(expand=True)

        title = Label(frame, text='Image Steganography', font=('Lucida Handwriting', 24), bg='#D8BFD8')
        title.pack(pady=20)

        encode = Button(frame, text="Encode", command=lambda: self.encode_frame1(frame),
                        font=('Zapfino', 14), bg='#e8c1c7')
        encode.pack(pady=10)

        decode = Button(frame, text="Decode", command=lambda: self.decode_frame1(frame),
                        font=('Zapfino', 14), bg='#e8c1c7')
        decode.pack(pady=10)

    def back(self, frame):
        frame.destroy()
        self.root.geometry("500x400")
        self.main(self.root)

    def encode_frame1(self, F):
        F.destroy()
        self.root.geometry("700x700")
        F2 = Frame(self.root, bg='#D8BFD8')
        F2.pack(expand=True)

        Label(F2, text='Select the Image in which \nyou want to hide text :',
              font=('Lucida Handwriting', 20), bg='#D8BFD8').pack(pady=10)

        Button(F2, text='Select', command=lambda: self.encode_frame2(F2),
               font=('Zapfino', 14), bg='#e8c1c7').pack(pady=5)

        Button(F2, text='Cancel', command=lambda: self.back(F2),
               font=('Zapfino', 14), bg='#e8c1c7').pack(pady=15)

    def decode_frame1(self, F):
        F.destroy()
        self.root.geometry("700x700")
        F2 = Frame(self.root, bg='#D8BFD8')
        F2.pack(expand=True)

        Label(F2, text='Select Image with Hidden text:',
              font=('Lucida Handwriting', 20), bg='#D8BFD8').pack(pady=10)

        Button(F2, text='Select', command=lambda: self.decode_frame2(F2),
               font=('Zapfino', 14), bg='#e8c1c7').pack(pady=5)

        Button(F2, text='Cancel', command=lambda: self.back(F2),
               font=('Zapfino', 14), bg='#e8c1c7').pack(pady=15)

    def encode_frame2(self, prev_frame):
        filepath = filedialog.askopenfilename(filetypes=[('Image Files', '*.png *.jpg *.jpeg')])
        if not filepath:
            messagebox.showerror("Error", "No image selected!")
            return

        prev_frame.destroy()
        self.root.geometry("600x600")
        frame = Frame(self.root, bg='#D8BFD8')
        frame.pack(expand=True)

        # Ensure the image is in RGB mode
        img = Image.open(filepath).convert("RGB")
        img_resized = img.resize((300, 200))
        photo = ImageTk.PhotoImage(img_resized)

        Label(frame, text='Selected Image', font=('Zapfino', 14), bg='#D8BFD8').pack(pady=5)
        img_label = Label(frame, image=photo)
        img_label.image = photo
        img_label.pack()

        Label(frame, text='Enter the secret message', font=('Lucida Handwriting', 16), bg='#D8BFD8').pack(pady=10)

        text_box = Text(frame, width=50, height=10)
        text_box.pack()

        Button(frame, text='Encode', font=('Zapfino', 14), bg='#e8c1c7',
               command=lambda: self.enc_fun(text_box, img, frame)).pack(pady=10)

        Button(frame, text='Cancel', font=('Zapfino', 14), bg='#e8c1c7',
               command=lambda: self.back(frame)).pack(pady=5)

    def decode_frame2(self, prev_frame):
        filepath = filedialog.askopenfilename(filetypes=[('Image Files', '*.png *.jpg *.jpeg')])
        if not filepath:
            messagebox.showerror("Error", "No image selected!")
            return

        prev_frame.destroy()
        self.root.geometry("700x700")
        frame = Frame(self.root, bg='#D8BFD8')
        frame.pack(expand=True)

        # Open and convert to RGB to ensure proper pixel access
        img = Image.open(filepath).convert("RGB")
        img_resized = img.resize((300, 200))
        photo = ImageTk.PhotoImage(img_resized)

        Label(frame, text='Selected Image', font=('Zapfino', 14), bg='#D8BFD8').pack(pady=5)
        img_label = Label(frame, image=photo)
        img_label.image = photo
        img_label.pack()

        hidden_data = self.decode(img)
        if not hidden_data:
            hidden_data = "No hidden message found."

        Label(frame, text='Hidden Message is:', font=('Lucida Handwriting', 14), bg='#D8BFD8').pack(pady=10)
        output_box = Text(frame, width=50, height=10)
        output_box.insert(INSERT, hidden_data)
        output_box.config(state='disabled')
        output_box.pack()

        Button(frame, text='Cancel', font=('Zapfino', 14), bg='#e8c1c7',
               command=lambda: self.back(frame)).pack(pady=15)

    def decode(self, image):
        image_data = iter(image.getdata())
        binary_data = ''
        decoded_message = ''

        try:
            while True:
                pixels = []
                for _ in range(3):  # 3 pixels = 9 values
                    pixels.extend(next(image_data)[:3])
                for i in pixels[:8]:
                    binary_data += str(i & 1)  # Get LSB

                # Decode 1 char from 8 bits
                char = chr(int(binary_data[-8:], 2))
                decoded_message += char

                # Stop at end delimiter
                if decoded_message.endswith("###END###"):
                    return decoded_message[:-8]
        except StopIteration:
            return ''

    def generate_Data(self, data):
        return [format(ord(i), '08b') for i in data]

    def modify_Pix(self, pix, data):
        datalist = self.generate_Data(data)
        imgData = iter(pix)
        for i, byte in enumerate(datalist):
            pixels = [value for value in next(imgData)[:3] +
                      next(imgData)[:3] +
                      next(imgData)[:3]]
            for j in range(8):
                if byte[j] == '0' and pixels[j] % 2 != 0:
                    pixels[j] -= 1
                elif byte[j] == '1' and pixels[j] % 2 == 0:
                    pixels[j] -= 1
            if i == len(datalist) - 1:
                if pixels[-1] % 2 == 0:
                    pixels[-1] -= 1
            else:
                if pixels[-1] % 2 != 0:
                    pixels[-1] -= 1
            yield tuple(pixels[:3])
            yield tuple(pixels[3:6])
            yield tuple(pixels[6:9])

    def encode_enc(self, image, data):
        width = image.size[0]
        x = y = 0
        for pixel in self.modify_Pix(image.getdata(), data):
            image.putpixel((x, y), pixel)
            if x == width - 1:
                x = 0
                y += 1
            else:
                x += 1

    def enc_fun(self, text_box, image, frame):
        # Append delimiter to the message so the decode function can detect its end
        data = text_box.get("1.0", "end-1c") + "###END###"
        if not data.strip() or data == "###END###":
            messagebox.showinfo("Oops!", "Please enter a message to encode.")
            return

        new_image = image.copy()
        self.encode_enc(new_image, data)

        save_path = filedialog.asksaveasfilename(defaultextension=".png",
                                                 filetypes=[("PNG files", "*.png")])
        if save_path:
            new_image.save(save_path)
            messagebox.showinfo("Success", f"Image saved at:\n{save_path}")
            self.back(frame)

# Run GUI
if __name__ == "__main__":
    root = Tk()
    app = IMG_Stegno()
    app.main(root)
    root.mainloop()
