import customtkinter as ctk
win = ctk.CTk()
win.title("TRAVEL MART")
win.geometry("500x600")

def switch_option(switch_to):
    if switch_to == 'login':

        Signup_page_option.configure(fg_color = 'white',text_color = 'black')
        login_page_option.configure(fg_color = '#1F6AA5',text_color='white')
        
        for widgets in page_frame.winfo_children():
            widgets.destroy()
        login_page()    
        
    else:
        login_page_option.configure(fg_color = 'white',text_color='black')
        Signup_page_option.configure(fg_color = '#1F6AA5',text_color = 'white')
        for widgets in page_frame.winfo_children():
            widgets.destroy()
        signup_page()    


login_page_option = ctk.CTkButton(
    win,text="Login",
    font=('Bold',20),text_color='white',
    width=120,height=40,
    corner_radius=10,border_width=2,
    border_color='white',hover=False,
    command=lambda:switch_option(switch_to = 'login'))

login_page_option.place(x=100,y=40)


Signup_page_option = ctk.CTkButton(
    win,text="Signup",
    font=('Bold',20),text_color='black',
    width=120,height=40,
    fg_color='white',
    corner_radius=10,border_width=2,
    border_color='white',hover=False,
    command=lambda:switch_option(switch_to = 'signup'))


Signup_page_option.place(x=290,y=40)



page_frame = ctk.CTkFrame(win,width=400,height=450,corner_radius=10)
page_frame.place(x=50,y=110)

def login_page():
    heading_lb = ctk.CTkLabel(page_frame, text = 'Login Page',
                              font=('Bold',30))
    heading_lb.place(x=130,y=10)

    email_entry = ctk.CTkEntry(page_frame,width=230,height=35,
                               placeholder_text='Email Address',
                               border_color='#3B8ED0',border_width=2,
                               corner_radius=10)
    email_entry.place(x=100,y=90 )

    password_entry = ctk.CTkEntry(page_frame,width=230,height=35,
                               placeholder_text='Password',
                               border_color='#3B8ED0',border_width=2,
                               corner_radius=10)
    password_entry.place(x=100,y=150 )
    login_btn = ctk.CTkButton(page_frame,text='Login',font = ('Bold',20),
                              width=180,height=40,text_color='white',
                              corner_radius=10,hover=False)
    login_btn.place(x=120,y=230)
    
def signup_page():
    heading_lb = ctk.CTkLabel(page_frame, text = 'Signup Page',
                              font=('Bold',30))
    heading_lb.place(x=130,y=10)  
    email_entry = ctk.CTkEntry(page_frame,width=230,height=35,
                               placeholder_text='Email Address',
                               border_color='#3B8ED0',border_width=2,
                               corner_radius=10)
    email_entry.place(x=100,y=90 )

    password_entry = ctk.CTkEntry(page_frame,width=230,height=35,
                               placeholder_text='Password',
                               border_color='#3B8ED0',border_width=2,
                               corner_radius=10)
    password_entry.place(x=100,y=150 )      
    confirm_password_entry = ctk.CTkEntry(page_frame,width=230,height=35,
                               placeholder_text='Confirm Password',
                               border_color='#3B8ED0',border_width=2,
                               corner_radius=10)
    confirm_password_entry.place(x=100,y=210 )  
    signup_btn = ctk.CTkButton(page_frame,text='Signup',font = ('Bold',20),
                              width=180,height=40,text_color='white',
                              corner_radius=10,hover=False)
    signup_btn.place(x=120,y=270)
            


login_page()

win.mainloop()