import customtkinter as ctk
from PIL import Image, ImageTk
from tkinter import messagebox
from CTkMessagebox import CTkMessagebox
from tkinter import StringVar

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")

win = ctk.CTk()
win.geometry('1000x700')


def switch(page):
    if page=='bus':
        bus_fun()
    else: 
        # for widgets in page_frame.winfo_children():
        #     widgets.destroy()
        air_fun()



frame = ctk.CTkFrame(win,width=800,height=700)

button_frame = ctk.CTkFrame(frame,width=800,height=35)

bus_button = ctk.CTkButton(button_frame,text="Bus",command=lambda:switch(page='bus'))
bus_button.pack(side='left',padx=10)
air_button = ctk.CTkButton(button_frame,text="Air",command=lambda:switch(page='air'))
air_button.pack(side='left',padx=10)
train_button = ctk.CTkButton(button_frame,text="Train")
train_button.pack(side='left',padx=10)
launch_button = ctk.CTkButton(button_frame,text="Launch")
launch_button.pack(side='left',padx=10)


button_frame.pack(pady=10)

frame.pack()

page_frame = ctk.CTkFrame(frame,width=1000,height=700)



def book_now_click(p):
    if p=='click':
         for widgets in page_frame.winfo_children():
          widgets.destroy()
    ticket_button_from()
        




#Ticket Button
def ticket_button_from():
    selected_seats = []
    max_selectable = 4
    
    # Header Frame
    seat_price = 1000
    header = ctk.CTkFrame(page_frame, corner_radius=10)
    header.pack(pady=10, padx=10, fill="x")
    
    # Image
    img = Image.open(r"C:\Users\User\Desktop\Travel-Mart\image\soudianac.png").resize((50, 50))
    logo = ImageTk.PhotoImage(img)
    logo_label = ctk.CTkLabel(header, image=logo, text="")
    logo_label.grid(row=0, column=0, rowspan=2, padx=10)
    
    # Bus Info
    ctk.CTkLabel(header, text="Soudia Coach Service", font=ctk.CTkFont(size=16, weight="bold")).grid(row=0, column=1, sticky="w")
    ctk.CTkLabel(header, text="1, Hino 1J Pluss, Non AC\nCoach No. #801-SCS", font=ctk.CTkFont(size=12)).grid(row=1, column=1, sticky="w")
    
    # Time Info
    ctk.CTkLabel(header, text="DEPARTURE\nDhaka\n06:15 AM", justify="center").grid(row=0, column=2, rowspan=2, padx=20)
    ctk.CTkLabel(header, text="ARRIVAL\nCox's Bazar\n05:30 PM", justify="center").grid(row=0, column=3, rowspan=2, padx=20)
    
    # Max Seats Note
    ctk.CTkLabel(page_frame, text="Maximum 4 seats can be selected.", font=ctk.CTkFont(size=12)).pack(pady=(5, 0))
    
    # Seat Grid Frame
    grid_frame = ctk.CTkFrame(page_frame)
    grid_frame.pack(pady=10)
    
    seat_status = {
        "A1": "available", "A2": "available", "A3": "available", "A4": "available",
        "B1": "available", "B2": "selected", "B3": "selected", "B4": "available",
        "C1": "available", "C2": "available", "C3": "available", "C4": "available",
    }
    
    buttons = {}
    
    def toggle_seat(seat):
        if seat_status[seat] == "sold":
            return
    
        if seat_status[seat] == "selected":
            seat_status[seat] = "available"
            selected_seats.remove(seat)
            buttons[seat].configure(fg_color="white", text_color="black")
        elif seat_status[seat] == "available":
            if len(selected_seats) >= max_selectable:
                messagebox.showwarning("Limit Reached", "You can select a maximum of 4 seats.")
                return
            seat_status[seat] = "selected"
            selected_seats.append(seat)
            buttons[seat].configure(fg_color="green", text_color="white")
    
        update_bottom_bar()
    
    # Build Seat Grid
    rows = ["A", "B", "C"]
    cols = ["1", "2", "3", "4"]
    
    for i, r in enumerate(rows):
        for j, c in enumerate(cols):
            seat = r + c
            color = "white"
            text_color = "black"
            if seat_status[seat] == "selected":
                color = "green"
                text_color = "white"
            elif seat_status[seat] == "sold":
                color = "gray"
            btn = ctk.CTkButton(grid_frame, text=seat, width=50, fg_color=color, text_color=text_color,
                                command=lambda s=seat: toggle_seat(s))
            btn.grid(row=i, column=j, padx=10, pady=10)
            buttons[seat] = btn
    
    # Bottom Bar
    bottom_bar = ctk.CTkFrame(page_frame, fg_color="#F0F0F0", corner_radius=0)
    bottom_bar.pack(side="bottom", fill="x")
    
    ticket_label = ctk.CTkLabel(bottom_bar, text="0 ticket(s) selected", font=ctk.CTkFont(size=12))
    ticket_label.pack(side="left", padx=20)
    
    price_label = ctk.CTkLabel(bottom_bar, text="৳0", font=ctk.CTkFont(size=14, weight="bold"), text_color="green")
    price_label.pack(side="right", padx=20)
    
    def update_bottom_bar():
        ticket_label.configure(text=f"{len(selected_seats)} ticket(s) selected")
        price_label.configure(text=f"৳{len(selected_seats) * seat_price}")
    
    # Continue Button
    def continue_booking():
        if not selected_seats:
            messagebox.showinfo("No Seats Selected", "Please select at least one seat.")
        else:
            messagebox.showinfo("Seats Selected", f"You selected: {', '.join(selected_seats)}")
    
    ctk.CTkButton(bottom_bar, text="CONTINUE", command=continue_booking).pack(side="bottom", pady=5)
    
    # Initial update
    update_bottom_bar()




def bus_collection():
    bus_collection_frame = ctk.CTkFrame(page_frame)
   
    main_frame = ctk.CTkFrame(bus_collection_frame, corner_radius=10)
    main_frame.pack(padx=20, pady=20, fill="x", expand=True)
    
    # Load and display image (adjust path accordingly)
    image_path = (r"C:\Users\User\Desktop\Travel-Mart\image\soudianac.png")
    img = Image.open(image_path).resize((50, 50))
    logo_img = ImageTk.PhotoImage(img)
    logo_label = ctk.CTkLabel(main_frame, image=logo_img, text="")
    logo_label.grid(row=0, column=0, rowspan=2, padx=(10, 15), pady=10)
    
    # Service Info
    title_label = ctk.CTkLabel(main_frame, text="Soudia Coach Service", font=ctk.CTkFont(size=16, weight="bold"))
    title_label.grid(row=0, column=1, sticky="w")
    
    route_label = ctk.CTkLabel(
        main_frame,
        text="1, Hino 1J Pluss, Non AC\nRoute: Dhaka - Chittagong - Amirabad - Chakaria - Cox's Bazar",
        font=ctk.CTkFont(size=12),
        justify="left"
    )
    route_label.grid(row=1, column=1, sticky="w")
    
    # Timing Info
    start_label = ctk.CTkLabel(main_frame, text="06:15 AM\nSat, 10 May\nDhaka", font=ctk.CTkFont(size=12), justify="center")
    start_label.grid(row=0, column=2, rowspan=2, padx=15)
    
    duration_label = ctk.CTkLabel(main_frame, text="11h 15m", font=ctk.CTkFont(size=12))
    duration_label.grid(row=0, column=3, rowspan=2, padx=5)
    
    end_label = ctk.CTkLabel(main_frame, text="05:30 PM\nSat, 10 May\nCox's Bazar", font=ctk.CTkFont(size=12), justify="center")
    end_label.grid(row=0, column=4, rowspan=2, padx=15)
    
    # Ticket Price and Button
    price_label = ctk.CTkLabel(main_frame, text="৳1,000", font=ctk.CTkFont(size=14, weight="bold"))
    price_label.grid(row=0, column=5, padx=10)
    
    book_btn = ctk.CTkButton(main_frame, text="BOOK TICKET", fg_color="#00C853", hover_color="#00B342",command=lambda:book_now_click(p='click'))
    book_btn.grid(row=1, column=5, padx=10)
    
    seats_label = ctk.CTkLabel(main_frame, text="36 Seat(s) Available", font=ctk.CTkFont(size=10))
    seats_label.grid(row=1, column=6, padx=5)
    
    # Bottom Feature Buttons
    feature_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
    feature_frame.grid(row=2, column=0, columnspan=7, pady=(15, 0), sticky="w")
    
    features = ["Cancellation Policy", "Boarding Point", "Dropping Point", "Amenities"]
    for feat in features:
        ctk.CTkButton(feature_frame, text=feat, fg_color="#E0F2F1", text_color="black", hover=False).pack(side="left", padx=5)
    bus_collection_frame.pack()    









def search_btn(p):
    if p=='search':
        bus_collection()
       




def bus_fun():
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("green")
    
 
    
    bus_frame = ctk.CTkFrame(page_frame,width=1000,height=500)
    
    # Variables
    trip_type = StringVar(value="oneway")
    
    # --- Trip Type ---
    trip_type_frame = ctk.CTkFrame(bus_frame, fg_color="transparent")
    radio_oneway = ctk.CTkRadioButton(trip_type_frame, text="One Way", variable=trip_type, value="oneway")
    radio_round = ctk.CTkRadioButton(trip_type_frame, text="Round Way", variable=trip_type, value="round")
    
    radio_oneway.grid(row=0, column=0, padx=10)
    radio_round.grid(row=0, column=1, padx=10)
    trip_type_frame.pack(pady=10, anchor="w", padx=20)
    
    # --- Main Search Frame ---
    search_frame = ctk.CTkFrame(bus_frame, corner_radius=10)
    search_frame.pack(padx=20, pady=10, fill="x", expand=True)
    
    # From Field
    from_entry = ctk.CTkEntry(search_frame, placeholder_text="From")
    from_entry.grid(row=0, column=0, padx=(10, 5), pady=10, ipadx=30)
    
    # Swap Button
    swap_button = ctk.CTkButton(search_frame, text="⇄", width=30)
    swap_button.grid(row=0, column=1, padx=5, pady=10)
    
    # To Field
    to_entry = ctk.CTkEntry(search_frame, placeholder_text="To")
    to_entry.grid(row=0, column=2, padx=5, pady=10, ipadx=30)
    
    # Date Picker Placeholder
    date_entry = ctk.CTkEntry(search_frame, placeholder_text="Pick a date")
    date_entry.grid(row=0, column=3, padx=5, pady=10, ipadx=20)
    
    # Add Return Trip Link (as button for now)
    return_trip = ctk.CTkButton(search_frame, text="+ ADD RETURN TRIP", fg_color="transparent", hover=False, text_color="orange")
    return_trip.grid(row=0, column=4, padx=5, pady=10)
    
    # Search Button
    search_button = ctk.CTkButton(search_frame, text="SEARCH", fg_color="green", text_color="white", corner_radius=8,command=lambda:search_btn(p="search"))
    search_button.grid(row=0, column=5, padx=10, pady=10, ipadx=10)
    
    bus_frame.place(x=0,y=0)

def air_fun():
    label = ctk.CTkLabel(page_frame,text='Hello world')
    label.place(x=0,y=0)







    
page_frame.pack()

win.mainloop()


