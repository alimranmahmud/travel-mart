

import customtkinter as ctk
from tkinter import messagebox
from PIL import Image, ImageTk
import os

win = ctk.CTk()
win.geometry('800x600')


def switch_page(page):
    if(page=='bus'):
        bus()
        bus()
     
    elif(page=='air'):
        print('air')
    elif(page=='trian'):
        print('train')
    else:
        print('launch')
   
main_frame = ctk.CTkFrame(win,width=800,height=500)

button_frame = ctk.CTkFrame(main_frame,width=780,height=40)

bus_button = ctk.CTkButton(button_frame,text='🚌Bus',command=lambda:switch_page(page = 'bus'))
bus_button.place(x=20,y=0)
air_button = ctk.CTkButton(button_frame,text='✈️Air',command=lambda:switch_page(page = 'air'))
air_button.place(x=220,y=0)
train_button = ctk.CTkButton(button_frame,text='🚉Train',command=lambda:switch_page(page = 'train'))
train_button.place(x=420,y=0)
launch_button = ctk.CTkButton(button_frame,text='🚢Launch',command=lambda:switch_page(page = 'launch'))
launch_button.place(x=620,y=0)

button_frame.place(x=10,y=10)

page_frame = ctk.CTkFrame(main_frame,width=780,height=500)
page_frame.place(x=10,y=70)
bus_frame = ctk.CTkFrame(page_frame,width=780,height=500)
def bus():


    bus_content_frame = ctk.CTkFrame(bus_frame,width=780,height=200)
 
    # logo
    image_path = (r"C:\Users\User\Desktop\Travel-Mart\image\tungipara.png")
    img = Image.open(image_path).resize((60, 60))
    logo_img = ImageTk.PhotoImage(img)
    logo_label = ctk.CTkLabel( bus_content_frame, image=logo_img, text="")
    logo_label.place(x=0,y=40)
    
    bus_name = ctk.CTkLabel(bus_content_frame,text="Tungipara Express",font=('arial',20,'bold'))
    bus_name.place(x=65,y=8)
    
    bus_cond = ctk.CTkLabel(bus_content_frame,text='1, 1J Supper Plus, Non AC',font=('arial',12))
    bus_cond.place(x=65,y=35)
    
    bus_route = ctk.CTkLabel(bus_content_frame,text='Route: Dhaka - Vatiapara -\n Gopalganj - Patgati - Chitalmari',font=('arial',12))
    bus_route.place(x=65,y=60)
    
    bus_time = ctk.CTkLabel(bus_content_frame,text='02:00 PM')
    bus_time.place(x=300,y=18)
    
    bus_date = ctk.CTkLabel(bus_content_frame,text='Fri, 9 May\nDhaka')
    bus_date.place(x=300,y=50)
    
    book_ticket = ctk.CTkButton(bus_content_frame,text="BOOK TICKET")
    book_ticket.place(x=450,y=40)
    
    bus_seats = ctk.CTkLabel(bus_content_frame,text='38 Seat(s) Available')
    bus_seats.place(x=460,y=70)
    

    
    bus_content_frame.place(x=0,y=0)

bus_frame.place(x=0,y=0)







main_frame.place(x=0,y=0)





win.mainloop()
