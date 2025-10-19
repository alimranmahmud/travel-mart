# import customtkinter as ctk
# from customtkinter import CTkImage
# from PIL import Image, ImageTk
# from tkcalendar import DateEntry
# import os
# from tkinter import messagebox
# from CTkMessagebox import CTkMessagebox
# from tkinter import StringVar

# from tkinter import StringVar, Tk

# win = ctk.CTk()
# win.geometry('1000x750')

# def search_btn_fun():
#     if(class_combo_from.get()==class_combo_to.get()):
#         messagebox.showwarning("you don't same station selected")
#     print(class_combo_from.get())
#     print(class_combo_to.get())
#     print(date_input.get())
#     print(class_combo.get())
# def train():
#     page_frame = ctk.CTkFrame(win,fg_color='red',width=1000,height=680)
#     page_frame.place(x=0,y=70)
    
#     #Train Frame : 
#     train_frame = ctk.CTkFrame(page_frame,width=1000,height=680,fg_color='red')
#     train_frame.place(x=0,y=0)
    
#     from_label = ctk.CTkLabel(train_frame,text='From')
#     from_label.place(x=150,y=20)
    
#     class_options_from = [
#         "Dhaka", "Chattogram","Cox's Bazar", "Sylhet", "Rajshahi", "Khulna", "Barisal",
#         "Rangpur"
#     ]
    
#     class_combo_from = ctk.CTkComboBox(train_frame,values=class_options_from, font=('arial',11), state="readonly",width=300)
#     class_combo_from.set("From Station")
#     class_combo_from.place(x=150,y=50)
    
#     to_label = ctk.CTkLabel(train_frame,text='To')
#     to_label.place(x=550,y=20)
    
    
#     class_options_to = [
#         "Cox's Bazar","Chattogram", "Dhaka", "Sylhet", "Rajshahi", "Khulna", "Barisal",
#         "Rangpur"
#     ]
    
#     class_combo_to= ctk.CTkComboBox(train_frame,values=class_options_to, font=('arial',11), state="readonly",width=300)
#     class_combo_to.set("To Station")
#     class_combo_to.place(x=550,y=50)
    
#     date_label = ctk.CTkLabel(train_frame,text='Date of Journey')
#     date_label.place(x=150,y=100)
    
#     date_input = DateEntry(train_frame,font=('airal',12),background="red",width=38,borderwidth=2)
#     date_input.place(x=190,y=170)
    
#     class_label = ctk.CTkLabel(train_frame,text="Choose a Class")
#     class_label.place(x=550,y=100)
    
#     class_options = [
#         "Choose a Class", "AC_B", "AC_S", "SNIGDHA", "F_BERTH", "F_SEAT",
#         "F_CHAIR", "S_CHAIR", "SHOVAN", "SHULOV", "AC_CHAIR"
#     ]
#     class_combo = ctk.CTkComboBox(train_frame, values=class_options, font=('arial',11), state="readonly")
#     class_combo.set("Choose a Class")
#     class_combo.place(x=550,y=130)
    
#     search_btn = ctk.CTkButton(train_frame, text="SEARCH TRAIN", fg_color="#A0CFC8", text_color="black",width=700, hover_color="#8DBBB4", height=45,command=lambda:search_btn_fun())
#     search_btn.place(x=150,y=200)
# def bus():
        
#         #Bus frame
#         bus_frame = ctk.CTkFrame(page_frame,width=1000,height=680)
#         bus_frame.place(x=0,y=0)
    
#         trip_type =  ctk.StringVar(value="oneway") 
#         ctk.set_appearance_mode("light")
#         ctk.set_default_color_theme("green")
#         trip_type_frame = ctk.CTkFrame(bus_frame, fg_color="transparent")
#         radio_oneway = ctk.CTkRadioButton(trip_type_frame, text="One Way", variable=trip_type, value="oneway")
#         radio_round = ctk.CTkRadioButton(trip_type_frame, text="Round Way", variable=trip_type, value="round")
        
#         radio_oneway.grid(row=0, column=0, padx=10)
#         radio_round.grid(row=0, column=1, padx=10)
#         trip_type_frame.pack(pady=10, anchor="w", padx=20)
        
#         # --- Main Search Frame ---
#         search_frame = ctk.CTkFrame(bus_frame, corner_radius=10)
#         search_frame.pack(padx=20, pady=10, fill="x", expand=True)
        
#         # From Field
#         from_entry = ctk.CTkEntry(search_frame, placeholder_text="From")
#         from_entry.grid(row=0, column=0, padx=(10, 5), pady=10, ipadx=30)
        
#         # Swap Button
#         swap_button = ctk.CTkButton(search_frame, text="⇄", width=30)
#         swap_button.grid(row=0, column=1, padx=5, pady=10)
        
#         # To Field
#         to_entry = ctk.CTkEntry(search_frame, placeholder_text="To")
#         to_entry.grid(row=0, column=2, padx=5, pady=10, ipadx=30)
        
#         # Date Picker Placeholder
#         date_entry = ctk.CTkEntry(search_frame, placeholder_text="Pick a date")
#         date_entry.grid(row=0, column=3, padx=5, pady=10, ipadx=20)
        
#         # Add Return Trip Link (as button for now)
#         return_trip = ctk.CTkButton(search_frame, text="+ ADD RETURN TRIP", fg_color="transparent", hover=False, text_color="orange")
#         return_trip.grid(row=0, column=4, padx=5, pady=10)
        
#         # Search Button
#         search_button = ctk.CTkButton(search_frame, text="SEARCH", fg_color="green", text_color="white", corner_radius=8,command=lambda:bus_search_btn(p="search"))
#         search_button.grid(row=0, column=5, padx=10, pady=10, ipadx=10)
        
#         bus_frame.place(x=0,y=0)  





# Initialize main window
# ctk.set_appearance_mode("light")
# ctk.set_default_color_theme("green")

# page_frame = ctk.CTkFrame(win,width=1000,height=680)
# page_frame.place(x=0,y=70)

# selected_seats = []
# max_selectable = 4
# seat_price = 1000

# select_seat_frame = ctk.CTkFrame(page_frame, corner_radius=10,width=1000,height=680)

# header = ctk.CTkFrame(select_seat_frame, corner_radius=10,width=600,height=100)
# header.place(x=200, y=10)

# img = Image.open(r"C:\Users\User\Desktop\Travel-Mart\image\soudianac.png").resize((50, 50))
# logo = ImageTk.PhotoImage(img)
# logo_label = ctk.CTkLabel(header, image=logo, text="")
# logo_label.place(x=20)

# name_label = ctk.CTkLabel(header,text='Soudia Coach Service',font=('arial',20,'bold'))
# name_label.place(x=100,y=5)
# text_label = ctk.CTkLabel(header,text='1, Hino 1J Pluss, Non AC')
# text_label.place(x=100,y=30)
# text_label2 = ctk.CTkLabel(header,text='Coach No. #801-SCS')
# text_label2.place(x=100,y=50)

# text_label3 = ctk.CTkLabel(header,text='DEPARTURE')
# text_label3.place(x=350,y=5)

# departure_label = ctk.CTkLabel(header,text='Dhaka')
# departure_label.place(x=350,y=30)

# departure_time = ctk.CTkLabel(header,text='06:15 AM')
# departure_time.place(x=350,y=50)

# text_label4 = ctk.CTkLabel(header,text='ARRIVAL')
# text_label4.place(x=500,y=5)

# arrival_label = ctk.CTkLabel(header,text='Dhaka')
# arrival_label.place(x=500,y=30)

# arrival_time = ctk.CTkLabel(header,text='06:15 AM')
# arrival_time.place(x=500,y=50)

# select_seat_frame.place(x=0,y=0)

# maximum_label = ctk.CTkLabel(select_seat_frame,text='Maximum 4 seats can be selected')
# maximum_label.place(x=400,y=120)

# #Seat Frame
# seat_frame = ctk.CTkFrame(select_seat_frame,width=1000,height=300)

# seat_frame.place(x=280,y=160)

#  # Seat Grid Frame
# grid_frame = ctk.CTkFrame(seat_frame)
# grid_frame.pack(pady=10)

# seat_status = {
#     "A1": "available", "A2": "available", "A3": "available", "A4": "available", "A5": "available", "A6": "available",
#     "B1": "available", "B2": "available", "B3": "available", "B4": "available", "B5": "available", "B6": "available",
#     "C1": "available", "C2": "available", "C3": "available", "C4": "available", "C5": "available", "C6": "available",
#     "D1": "available", "D2": "available", "D3": "available", "D4": "available", "D5": "available", "D6": "available",
#     "E1": "available", "E2": "available", "E3": "available", "E4": "available", "E5": "available", "E6": "available",
# }

# buttons = {}

# def toggle_seat(seat):
#     if seat_status[seat] == "sold":
#         return

#     if seat_status[seat] == "selected":
#         seat_status[seat] = "available"
#         selected_seats.remove(seat)
#         buttons[seat].configure(fg_color="white", text_color="black")
#     elif seat_status[seat] == "available":
#         if len(selected_seats) >= max_selectable:
#             messagebox.showwarning("Limit Reached", "You can select a maximum of 4 seats.")
#             return
#         seat_status[seat] = "selected"
#         selected_seats.append(seat)
#         buttons[seat].configure(fg_color="green", text_color="white")

#     update_bottom_bar()

# # Build Seat Grid
# rows = ["A", "B", "C", "D", "E"]
# cols = ["1", "2", "3", "4", "5", "6"]

# for i, r in enumerate(rows):
#     for j, c in enumerate(cols):
#         seat = r + c
#         color = "white"
#         text_color = "black"
#         if seat_status[seat] == "selected":
#             color = "green"
#             text_color = "white"
#         elif seat_status[seat] == "sold":
#             color = "gray"
#         btn = ctk.CTkButton(grid_frame, text=seat, width=50, fg_color=color, text_color=text_color,
#                             command=lambda s=seat: toggle_seat(s))
#         btn.grid(row=i, column=j, padx=10, pady=10)
#         buttons[seat] = btn

# # Bottom Bar
# bottom_bar = ctk.CTkFrame(seat_frame, fg_color="#F0F0F0", corner_radius=0)
# bottom_bar.pack(side="bottom", fill="x")

# ticket_label = ctk.CTkLabel(bottom_bar, text="0 ticket(s) selected", font=ctk.CTkFont(size=12))
# ticket_label.pack(side="left", padx=20)

# price_label = ctk.CTkLabel(bottom_bar, text="৳0", font=ctk.CTkFont(size=14, weight="bold"), text_color="green")
# price_label.pack(side="right", padx=20)

# def update_bottom_bar():
#     ticket_label.configure(text=f"{len(selected_seats)} ticket(s) selected")
#     price_label.configure(text=f"৳{len(selected_seats) * seat_price}")

# # Continue Button
# def continue_booking():
#     if not selected_seats:
#         messagebox.showinfo("No Seats Selected", "Please select at least one seat.")
#     else:
#         messagebox.showinfo("Seats Selected", f"You selected: {', '.join(selected_seats)}")

# ctk.CTkButton(bottom_bar, text="CONTINUE", command=continue_booking).pack(side="bottom", pady=5)

# # Initial update
# update_bottom_bar()









# win.mainloop()

# import customtkinter as ctk
# import tkinter.font as tkFont

# # Initialize CustomTkinter
# ctk.set_appearance_mode("dark")
# ctk.set_default_color_theme("blue")

# # Root window
# root = ctk.CTk()
# root.geometry("600x400")
# root.title("Travel App Banner")

# # Fonts similar to the image
# font_title = tkFont.Font(family="Helvetica", size=16, weight="normal")
# font_time_to = tkFont.Font(family="Helvetica", size=20, weight="bold")
# font_travel = tkFont.Font(family="Arial Black", size=36, weight="bold")
# font_explore = tkFont.Font(family="Impact", size=42, weight="bold")
# font_sub = tkFont.Font(family="Helvetica", size=12, weight="normal")

# # "It's"
# label_its = ctk.CTkLabel(root, text="It's", font=font_title)
# label_its.pack(pady=(20, 0))

# # "Time To"
# label_time_to = ctk.CTkLabel(root, text="Time To", font=font_time_to)
# label_time_to.pack()

# # "Travel"
# label_travel = ctk.CTkLabel(root, text="Travel", font=font_travel, text_color="yellow")
# label_travel.pack()

# # "EXPLORE"
# label_explore = ctk.CTkLabel(root, text="EXPLORE", font=font_explore, text_color="white")
# label_explore.pack()

# # "The World With Us !"
# label_sub = ctk.CTkLabel(root, text="The World With Us !", font=font_sub)
# label_sub.pack(pady=(10, 0))

# root.mainloop()


import customtkinter as ctk

# Initialize CustomTkinter
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Root window
root = ctk.CTk()
root.geometry("600x400")
root.title("Travel App Banner")

# Use CTkFont for all fonts
font_title = ctk.CTkFont(family="Helvetica", size=16)
font_time_to = ctk.CTkFont(family="Helvetica", size=20, weight="bold")
font_travel = ctk.CTkFont(family="Arial Black", size=36, weight="bold")
font_explore = ctk.CTkFont(family="Impact", size=42, weight="bold")
font_sub = ctk.CTkFont(family="Helvetica", size=12)

# "It's"
label_its = ctk.CTkLabel(root, text="It's", font=font_title)
label_its.pack(pady=(20, 0))

# "Time To"
label_time_to = ctk.CTkLabel(root, text="Time To", font=font_time_to)
label_time_to.pack()

# "Travel"
label_travel = ctk.CTkLabel(root, text="Travel", font=font_travel, text_color="yellow")
label_travel.pack()

# "EXPLORE"
label_explore = ctk.CTkLabel(root, text="EXPLORE", font=font_explore, text_color="white")
label_explore.pack()

# "The World With Us !"
label_sub = ctk.CTkLabel(root, text="The World With Us !", font=font_sub)
label_sub.pack(pady=(10, 0))

root.mainloop()