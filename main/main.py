import customtkinter as ctk
from customtkinter import CTkImage
from PIL import Image, ImageTk
from tkcalendar import DateEntry
import os
from tkinter import messagebox
from CTkMessagebox import CTkMessagebox
from tkinter import StringVar


win = ctk.CTk()
win.geometry('1000x750')

#Main frame 
def window():

    #Switch Page Funcion Called
    def switch_page(page):
        if (page=='bus'):
            for widgets in page_frame.winfo_children():
                widgets.destroy()      
            bus()
        elif (page=='air'):
            for widgets in page_frame.winfo_children():
                widgets.destroy()            
            air()
        elif (page=='train'):
            for widgets in page_frame.winfo_children():
                widgets.destroy()            
            train()
        elif (page=='launch'):
            for widgets in page_frame.winfo_children():
                widgets.destroy()            
            launch()
        else:
            print("ERROR")

        
    
    main_frame = ctk.CTkFrame(win,width=1000,height=750)
    main_frame.place(x=0,y=20)
    #Button frame
    button_frame = ctk.CTkFrame(main_frame,width=1000,height=40)
    button_frame.place(x=0,y=0)

    bus_button = ctk.CTkButton(button_frame,text='Bus',command=lambda:switch_page(page='bus'))
    bus_button.place(x=120,y=10)
    air_button = ctk.CTkButton(button_frame,text='Air',command=lambda:switch_page(page='air'))
    air_button.place(x=320,y=10)
    train_button = ctk.CTkButton(button_frame,text='Train',command=lambda:switch_page(page='train'))
    train_button.place(x=520,y=10)
    launch_button = ctk.CTkButton(button_frame,text='Launch',command=lambda:switch_page(page='launch'))
    launch_button.place(x=720,y=10)

    #page frame
    page_frame = ctk.CTkFrame(main_frame,width=1000,height=680)
    page_frame.place(x=0,y=70)
    
    #BUS FUNCTION
    def bus():
        
        #Bus frame
        bus_frame = ctk.CTkFrame(page_frame,width=1000,height=680)
        bus_frame.place(x=0,y=0)

        
        # FROM input
        from_entry = ctk.CTkEntry(bus_frame, placeholder_text="From", width=200)
        from_entry.place(x=20, y=50)
        
        # TO input
        to_entry = ctk.CTkEntry(bus_frame, placeholder_text="To", width=200)
        to_entry.place(x=280, y=50)
        
        # Swap icon (optional, you can draw or use Unicode ↔)
        swap_label = ctk.CTkLabel(bus_frame, text="↔", font=("Arial", 18))
        swap_label.place(x=240, y=52)
        
        # Date Picker
        date_label = ctk.CTkLabel(bus_frame, text="Journey Date", text_color="gray")
        date_label.place(x=550, y=25)
        date_picker = DateEntry(bus_frame, width=20, font=('Arial', 12), background='green')
        date_picker.place(x=650, y=70)
        

        
        # Search Button
        search_btn = ctk.CTkButton(bus_frame, text="SEARCH", fg_color="green", hover_color="#007f00", width=120,command=lambda:bus_search_btn(p='search'))
        search_btn.place(x=750, y=45)

    #Bus Search Button Function
    def bus_search_btn(p):
        if (p=='search'):
            for widgets in page_frame.winfo_children():
                widgets.destroy()             
            bus_group_function()
            bus_group_function()
            bus_group_function()
            bus_group_function()

    #Bus Book Button Function
    def book_btn(page):
        if(page=='book'):
            for widgets in page_frame.winfo_children():
                widgets.destroy()            
            bus_ticket_button_from()

    #Bus Group
    def bus_group_function():
        bus_content_frame = ctk.CTkFrame(page_frame,width=1000,height=200)
     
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
        
        book_ticket = ctk.CTkButton(bus_content_frame,text="BOOK TICKET",command=lambda:book_btn(page='book'))
        book_ticket.place(x=450,y=40)
        
        bus_seats = ctk.CTkLabel(bus_content_frame,text='38 Seat(s) Available')
        bus_seats.place(x=460,y=70) 
        bus_content_frame.pack()       

    #Bus Ticket Function
    def bus_ticket_button_from():
        
        
       
        selected_seats = []
        max_selectable = 4
        seat_price = 1000
        
        select_seat_frame = ctk.CTkFrame(page_frame, corner_radius=10,width=1000,height=680)
        
        header = ctk.CTkFrame(select_seat_frame, corner_radius=10,width=600,height=100)
        header.place(x=200, y=10)
        
        img = Image.open(r"C:\Users\User\Desktop\Travel-Mart\image\soudianac.png").resize((50, 50))
        logo = ImageTk.PhotoImage(img)
        logo_label = ctk.CTkLabel(header, image=logo, text="")
        logo_label.place(x=20)
        
        name_label = ctk.CTkLabel(header,text='Soudia Coach Service',font=('arial',20,'bold'))
        name_label.place(x=100,y=5)
        text_label = ctk.CTkLabel(header,text='1, Hino 1J Pluss, Non AC')
        text_label.place(x=100,y=30)
        text_label2 = ctk.CTkLabel(header,text='Coach No. #801-SCS')
        text_label2.place(x=100,y=50)
        
        text_label3 = ctk.CTkLabel(header,text='DEPARTURE')
        text_label3.place(x=350,y=5)
        
        departure_label = ctk.CTkLabel(header,text='Dhaka')
        departure_label.place(x=350,y=30)
        
        departure_time = ctk.CTkLabel(header,text='06:15 AM')
        departure_time.place(x=350,y=50)
        
        text_label4 = ctk.CTkLabel(header,text='ARRIVAL')
        text_label4.place(x=500,y=5)
        
        arrival_label = ctk.CTkLabel(header,text='Dhaka')
        arrival_label.place(x=500,y=30)
        
        arrival_time = ctk.CTkLabel(header,text='06:15 AM')
        arrival_time.place(x=500,y=50)
        
        select_seat_frame.place(x=0,y=0)
        
        maximum_label = ctk.CTkLabel(select_seat_frame,text='Maximum 4 seats can be selected')
        maximum_label.place(x=400,y=120)
        
        #Seat Frame
        seat_frame = ctk.CTkFrame(select_seat_frame,width=1000,height=300)
        
        seat_frame.place(x=280,y=160)
        
         # Seat Grid Frame
        grid_frame = ctk.CTkFrame(seat_frame)
        grid_frame.pack(pady=10)
        
        seat_status = {
            "A1": "available", "A2": "available", "A3": "available", "A4": "available", "A5": "available", "A6": "available",
            "B1": "available", "B2": "available", "B3": "available", "B4": "available", "B5": "available", "B6": "available",
            "C1": "available", "C2": "available", "C3": "available", "C4": "available", "C5": "available", "C6": "available",
            "D1": "available", "D2": "available", "D3": "available", "D4": "available", "D5": "available", "D6": "available",
            "E1": "available", "E2": "available", "E3": "available", "E4": "available", "E5": "available", "E6": "available",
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
        rows = ["A", "B", "C", "D", "E"]
        cols = ["1", "2", "3", "4", "5", "6"]
        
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
        bottom_bar = ctk.CTkFrame(seat_frame, fg_color="#F0F0F0", corner_radius=0)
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
        
    #AIR FUNCTION
    def air():

        #air frame
        air_frame = ctk.CTkFrame(page_frame,width=1000,height=680)
        air_frame.place(x=100,y=0)
    
        LABEL_FONT = ("Segoe UI", 10, "bold")
        VALUE_FONT = ("Segoe UI", 13, "bold")
        SUB_FONT = ("Segoe UI", 9)
        
        # Dummy Icons (replace with your own image paths)
        def load_icon(path, size=(20, 20)):
            if os.path.exists(path):
                return ctk.CTkImage(Image.open(path).resize(size))
            return None
        
        location_icon = load_icon("location.png")
        switch_icon = load_icon("switch.png")
        pin_icon = load_icon("pin.png")
        
        # Trip Type Selection
        trip_type_frame = ctk.CTkFrame(air_frame, fg_color="white")
        trip_type_frame.pack(anchor="w", pady=5, padx=15)
        
        trip_type = ctk.StringVar(value="One Way")
        for t in ["One Way", "Round Way", "Multi City"]:
            ctk.CTkRadioButton(
                master=trip_type_frame,
                text=t,
                variable=trip_type,
                value=t,
                font=ctk.CTkFont(size=12)
            ).pack(side="left", padx=15)
        
        # Main Frame
        main_frame = ctk.CTkFrame(air_frame, fg_color="white")
        main_frame.pack(padx=15, pady=10, fill="x")
        
        def create_card(parent, title, main, sub, icon=None):
            card = ctk.CTkFrame(parent, fg_color="white", corner_radius=10, border_color="#ddd", border_width=1)
            card.pack(side="left", padx=7, pady=5)
        
            label = ctk.CTkLabel(card, text=title, text_color="green", font=LABEL_FONT)
            label.pack(anchor="w", padx=10, pady=(5, 0))
        
            body = ctk.CTkFrame(card, fg_color="white")
            body.pack(anchor="w", padx=10)
        
            if icon:
                icon_label = ctk.CTkLabel(body, image=icon, text="")
                icon_label.pack(side="left", padx=(0, 5))
        
            main_label = ctk.CTkLabel(body, text=main, font=VALUE_FONT, text_color="black")
            main_label.pack(side="left")
        
            sub_label = ctk.CTkLabel(card, text=sub, font=SUB_FONT, text_color="gray")
            sub_label.pack(anchor="w", padx=10, pady=(0, 8))
        
        # Flying From
        create_card(main_frame, "Flying From", "Dhaka", "DAC, Hazrat Shahjalal International Airport", location_icon)
        
        # Switch Icon
        switch_holder = ctk.CTkLabel(main_frame, image=switch_icon, text="")
        switch_holder.pack(side="left", pady=25, padx=5)
        
        # Flying To
        create_card(main_frame, "Flying To", "Cox's Bazar", "CXB, Cox's Bazar Airport", pin_icon)
        
        # Journey Date
        journey_card = ctk.CTkFrame(main_frame, fg_color="white", corner_radius=10, border_color="#ddd", border_width=1)
        journey_card.pack(side="left", padx=7, pady=5)
        
        ctk.CTkLabel(journey_card, text="Journey Date", text_color="green", font=LABEL_FONT).pack(anchor="w", padx=10, pady=(5, 0))
        ctk.CTkLabel(journey_card, text="May 13, 2025", font=VALUE_FONT, text_color="black").pack(anchor="w", padx=10)
        ctk.CTkLabel(journey_card, text="Tuesday    + ADD RETURN TRIP", font=SUB_FONT, text_color="orange").pack(anchor="w", padx=10, pady=(0, 8))
        
        # Traveler & Class
        create_card(main_frame, "Traveler, Class", "1 Traveler(s)", "Economy")
        
        # Search Button
        search_btn = ctk.CTkButton(main_frame, text="SEARCH", fg_color="#00AA4F", hover_color="#008C3A", text_color="white", width=100, height=40, font=ctk.CTkFont(size=13, weight="bold"))
        search_btn.pack(side="left", padx=15)

    #TRAIN FUNCTION
    def train():

        #Train Frame : 
        train_frame = ctk.CTkFrame(page_frame,width=1000,height=680)
        train_frame.place(x=0,y=0)
        
        from_label = ctk.CTkLabel(train_frame,text='From')
        from_label.place(x=150,y=20)
        
        class_options_from = [
            "Dhaka", "Chattogram","Cox's Bazar", "Sylhet", "Rajshahi", "Khulna", "Barisal",
            "Rangpur"
        ]
        
        class_combo_from = ctk.CTkComboBox(train_frame,values=class_options_from, font=('arial',11), state="readonly",width=300)
        class_combo_from.set("From Station")
        class_combo_from.place(x=150,y=50)
        
        to_label = ctk.CTkLabel(train_frame,text='To')
        to_label.place(x=550,y=20)
        
        
        class_options_to = [
            "Cox's Bazar","Chattogram", "Dhaka", "Sylhet", "Rajshahi", "Khulna", "Barisal",
            "Rangpur"
        ]
        
        class_combo_to= ctk.CTkComboBox(train_frame,values=class_options_to, font=('arial',11), state="readonly",width=300)
        class_combo_to.set("To Station")
        class_combo_to.place(x=550,y=50)
        
        date_label = ctk.CTkLabel(train_frame,text='Date of Journey')
        date_label.place(x=150,y=100)
        
        date_input = DateEntry(train_frame,font=('airal',12),background="red",width=38,borderwidth=2)
        date_input.place(x=190,y=170)
        
        class_label = ctk.CTkLabel(train_frame,text="Choose a Class")
        class_label.place(x=550,y=100)
        
        class_options = [
            "Choose a Class", "AC_B", "AC_S", "SNIGDHA", "F_BERTH", "F_SEAT",
            "F_CHAIR", "S_CHAIR", "SHOVAN", "SHULOV", "AC_CHAIR"
        ]
        class_combo = ctk.CTkComboBox(train_frame, values=class_options, font=('arial',11), state="readonly")
        class_combo.set("Choose a Class")
        class_combo.place(x=550,y=130)
        
        search_btn = ctk.CTkButton(train_frame, text="SEARCH TRAIN", fg_color="#A0CFC8", text_color="black",width=700, hover_color="#8DBBB4", height=45,command=lambda:search_btn_fun())
        search_btn.place(x=150,y=200)
        
    #LAUNCH FUNCTION
    def launch():
        # Launch frame
        lauch_frame = ctk.CTkFrame(page_frame,width=1000)
        lauch_frame.place(x=0,y=0)
    
        
        # --- Main Search Frame ---
        search_frame = ctk.CTkFrame(lauch_frame, corner_radius=10)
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
        # date_entry = ctk.CTkEntry(search_frame, placeholder_text="Pick a date")
        # date_entry.grid(row=0, column=3, padx=5, pady=10, ipadx=20)

                # Date Picker
        date_label = ctk.CTkLabel(search_frame, text="Journey Date", text_color="gray")
        date_label.place(x=500, y=15)
        date_picker = DateEntry(search_frame, width=20, font=('Arial', 12), background='green')
        date_picker._set_text('Pick a date')
        date_picker.grid(row=0, column=3, padx=5, pady=10, ipadx=20)
        
        # Add Return Trip Link (as button for now)
        return_trip = ctk.CTkButton(search_frame, text="+ ADD RETURN TRIP", fg_color="transparent", hover=False, text_color="orange")
        return_trip.grid(row=0, column=4, padx=5, pady=10)
        
        # Search Button
        search_button = ctk.CTkButton(search_frame, text="SEARCH", fg_color="green", text_color="white", corner_radius=8,command=lambda:search_btn(p="search"))
        search_button.grid(row=0, column=5, padx=10, pady=10, ipadx=10)





window()
win.mainloop()