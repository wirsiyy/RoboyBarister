import tkinter as tk
from tkinter import ttk, messageboxz"
from PIL import Image, ImageTK
import sys

# Create main window
root = tk.Tk()
root.title("Izzy Restaurant - Robot Waiter")
root.geometry("800x700")
# root.configure(bg="#f5f5f")
image = Image.open("path/to/b-005.jpg")
img = ImageTk.PhotoImage(image)
label = tk.label(root, image=img)
label.pack()
root.mainloop()











# Set styles
style = ttk.Style()
style.configure("Title.TLabel", font=("Arial", 24, "bold"), foreground="#2c3e50", background="#f5f5f5")
style.configure("Header.TLabel", font=("Arial", 16, "bold"), foreground="#34495e", background="#f5f5f5")
style.configure("Normal.TLabel", font=("Arial", 12), foreground="#2c3e50", background="#f5f5f5")
style.configure("Warning.TLabel", font=("Arial", 14, "bold"), foreground="#e74c3c", background="#f5f5f5")
style.configure("Success.TLabel", font=("Arial", 14, "bold"), foreground="#27ae60", background="#f5f5f5")

# Button styles
style.configure("Primary.TButton", font=("Arial", 12, "bold"), 
                background="#3498db", foreground="black", padding=10)
style.map("Primary.TButton",
          background=[('active', '#2980b9'), ('pressed', '#2980b9')])

style.configure("Danger.TButton", font=("Arial", 12, "bold"),
                background="#e74c3c", foreground="black", padding=10)
style.configure("Success.TButton", font=("Arial", 12, "bold"),
                background="#27ae60", foreground="black", padding=10)

# Entry style
style.configure("Custom.TEntry", font=("Arial", 12), padding=8)

# Global variables
current_frame = None
name = ""
order = ""
price = 0
numOfPlates = 0
total = 0
total2 = 0
client_restriction = ""

def clear_frame():
    """Clear all widgets from the current frame"""
    global current_frame
    if current_frame:
        current_frame.destroy()
    current_frame = tk.Frame(root, bg="#f5f5f5")
    current_frame.pack(fill="both", expand=True, padx=50, pady=20)

def show_welcome():
    """Show welcome screen"""
    clear_frame()
    
    title = ttk.Label(current_frame, text="Welcome to Izzy Restaurant", style="Title.TLabel")
    title.pack(pady=30)
    
    subtitle = ttk.Label(current_frame, text="I am your robot waiter", style="Header.TLabel")
    subtitle.pack(pady=10)
    
    question = ttk.Label(current_frame, text="Would you like to look at our menu?", style="Normal.TLabel")
    question.pack(pady=30)
    
    # Button frame
    button_frame = tk.Frame(current_frame, bg="#f5f5f5")
    button_frame.pack(pady=20)
    
    yes_btn = ttk.Button(button_frame, text="YES", style="Primary.TButton", 
                         command=lambda: show_name_input("Y"))
    yes_btn.pack(side="left", padx=10)
    
    no_btn = ttk.Button(button_frame, text="NO", style="Danger.TButton",
                       command=lambda: show_name_input("N"))
    no_btn.pack(side="left", padx=10)

def show_name_input(response):
    """Show name input screen"""
    global name
    
    if response == "N":
        clear_frame()
        message = ttk.Label(current_frame, text="Okay, you can place your order when you are ready!", 
                           style="Normal.TLabel")
        message.pack(pady=50)
        
        goodbye = ttk.Label(current_frame, text="Thank you for visiting Izzy Restaurant!", 
                           style="Header.TLabel")
        goodbye.pack(pady=20)
        
        tk.Button(current_frame, text="Exit", font=("Arial", 12), bg="#3498db", fg="white",
                 padx=20, pady=10, command=root.quit).pack(pady=30)
        return
    
    clear_frame()
    
    title = ttk.Label(current_frame, text="Customer Information", style="Header.TLabel")
    title.pack(pady=20)
    
    name_label = ttk.Label(current_frame, text="What is your name?", style="Normal.TLabel")
    name_label.pack(pady=10)
    
    name_entry = ttk.Entry(current_frame, font=("Arial", 12), width=30)
    name_entry.pack(pady=10)
    name_entry.focus()
    
    def submit_name():
        global name
        name = name_entry.get().strip()
        if not name:
            messagebox.showwarning("Input Required", "Please enter your name")
            return
        
        if name.lower() == "ben":
            show_ben_check()
        else:
            show_menu()
    
    submit_btn = ttk.Button(current_frame, text="Submit", style="Primary.TButton", command=submit_name)
    submit_btn.pack(pady=20)

def show_ben_check():
    """Check if Ben is evil"""
    clear_frame()
    
    warning = ttk.Label(current_frame, text="You're not welcome here evil ben!", 
                       style="Warning.TLabel")
    warning.pack(pady=30)
    
    question = ttk.Label(current_frame, text="Are you evil?", style="Normal.TLabel")
    question.pack(pady=20)
    
    # Button frame
    button_frame = tk.Frame(current_frame, bg="#f5f5f5")
    button_frame.pack(pady=10)
    
    yes_btn = ttk.Button(button_frame, text="YES", style="Danger.TButton",
                        command=lambda: show_exit("Get out of here evil ben!"))
    yes_btn.pack(side="left", padx=10)
    
    no_btn = ttk.Button(button_frame, text="NO", style="Success.TButton",
                       command=lambda: show_welcome_ben())
    no_btn.pack(side="left", padx=10)

def show_welcome_ben():
    """Welcome good Ben"""
    clear_frame()
    
    welcome = ttk.Label(current_frame, text="Oh, so you're one of those good bens, come in!", 
                       style="Success.TLabel")
    welcome.pack(pady=50)
    
    tk.Button(current_frame, text="Continue", font=("Arial", 12), bg="#27ae60", fg="white",
             padx=20, pady=10, command=show_menu).pack(pady=20)

def show_menu():
    """Show menu selection"""
    clear_frame()
    
    title = ttk.Label(current_frame, text=f"Hello {name}, thank you for coming today!", 
                     style="Header.TLabel")
    title.pack(pady=20)
    
    subtitle = ttk.Label(current_frame, text="Can I take your order please?", 
                        style="Normal.TLabel")
    subtitle.pack(pady=10)
    
    menu_label = ttk.Label(current_frame, text="Here is what we are serving:", 
                          style="Normal.TLabel")
    menu_label.pack(pady=10)
    
    # Menu items with prices
    menu_frame = tk.Frame(current_frame, bg="#ecf0f1", relief="ridge", bd=2)
    menu_frame.pack(pady=20, padx=50, fill="x")
    
    menu_items = [
        ("Salad", "$23"),
        ("Chicken", "$19"),
        ("Pizza", "$14"),
        ("Meat Burger", "$10")
    ]
    
    for item, price_text in menu_items:
        item_frame = tk.Frame(menu_frame, bg="#ecf0f1")
        item_frame.pack(fill="x", padx=20, pady=10)
        
        item_label = tk.Label(item_frame, text=item, font=("Arial", 12, "bold"), 
                             bg="#ecf0f1", fg="#2c3e50", width=15, anchor="w")
        item_label.pack(side="left")
        
        price_label = tk.Label(item_frame, text=price_text, font=("Arial", 12), 
                              bg="#ecf0f1", fg="#27ae60")
        price_label.pack(side="right")
    
    # Order selection
    order_label = ttk.Label(current_frame, text="What would you like to order?", 
                           style="Normal.TLabel")
    order_label.pack(pady=20)
    
    order_var = tk.StringVar()
    order_combo = ttk.Combobox(current_frame, textvariable=order_var, 
                              values=["salat", "chicken", "pizza", "Meat burger"],
                              font=("Arial", 12), width=25)
    order_combo.pack(pady=10)
    
    def submit_order():
        global order, price
        order = order_var.get().strip().lower()
        
        # Price assignment
        if order == "salat":
            price = 23
        elif order == "chicken":
            price = 19
        elif order == "pizza":
            price = 14
        elif order == "meat burger":
            price = 10
        else:
            messagebox.showwarning("Invalid Order", "We don't have that, sorry!")
            return
        
        show_quantity()

    submit_btn = ttk.Button(current_frame, text="Select Order", style="Primary.TButton", 
                           command=submit_order)
    submit_btn.pack(pady=20)

def show_quantity():
    """Show quantity selection"""
    clear_frame()
    
    title = ttk.Label(current_frame, text=f"{order.title()}! Sounds good {name}", 
                     style="Header.TLabel")
    title.pack(pady=20)
    
    price_label = ttk.Label(current_frame, text=f"This will cost you ${price}", 
                           style="Normal.TLabel")
    price_label.pack(pady=10)
    
    quantity_label = ttk.Label(current_frame, text=f"How many plates of {order} would you like?", 
                              style="Normal.TLabel")
    quantity_label.pack(pady=30)
    
    quantity_var = tk.StringVar(value="1")
    quantity_spin = ttk.Spinbox(current_frame, from_=1, to=20, textvariable=quantity_var,
                               font=("Arial", 12), width=10)
    quantity_spin.pack(pady=10)
    
    def submit_quantity():
        global numOfPlates, total, total2
        try:
            numOfPlates = int(quantity_var.get())
            total = price * numOfPlates
            total2 = total + 15
            
            show_extras()
        except ValueError:
            messagebox.showwarning("Invalid Input", "Please enter a valid number")
    
    submit_btn = ttk.Button(current_frame, text="Continue", style="Primary.TButton", 
                           command=submit_quantity)
    submit_btn.pack(pady=30)

def show_extras():
    """Show extras selection"""
    clear_frame()
    
    title = ttk.Label(current_frame, text=f"{numOfPlates} plates of {order}", 
                     style="Header.TLabel")
    title.pack(pady=20)
    
    total_label = ttk.Label(current_frame, text=f"Total: ${total}", 
                           style="Normal.TLabel")
    total_label.pack(pady=10)
    
    # Determine extra type based on order
    if order == "chicken" or order == "meat burger":
        extra_type = "plantain"
        extra_price = 15
    elif order == "pizza":
        extra_type = "potato"
        extra_price = 10
    else:
        extra_type = None
    
    if extra_type:
        extra_label = ttk.Label(current_frame, 
                               text=f"Do you want extra {extra_type} with your {order}? (+${extra_price})", 
                               style="Normal.TLabel")
        extra_label.pack(pady=30)
        
        # Button frame
        button_frame = tk.Frame(current_frame, bg="#f5f5f5")
        button_frame.pack(pady=10)
        
        def add_extra():
            global total
            total += extra_price
            show_dietary_restrictions()
        
        yes_btn = ttk.Button(button_frame, text=f"YES (+${extra_price})", style="Success.TButton",
                           command=add_extra)
        yes_btn.pack(side="left", padx=10)
        
        no_btn = ttk.Button(button_frame, text="NO", style="Primary.TButton",
                          command=show_dietary_restrictions)
        no_btn.pack(side="left", padx=10)
    else:
        tk.Button(current_frame, text="Continue", font=("Arial", 12), bg="#3498db", fg="white",
                 padx=20, pady=10, command=show_dietary_restrictions).pack(pady=30)

def show_dietary_restrictions():
    """Show dietary restrictions input"""
    clear_frame()
    
    title = ttk.Label(current_frame, text="Dietary Restrictions", style="Header.TLabel")
    title.pack(pady=20)
    
    question = ttk.Label(current_frame, 
                        text="Do you have any dietary restrictions?",
                        style="Normal.TLabel")
    question.pack(pady=20)
    
    # Button frame
    button_frame = tk.Frame(current_frame, bg="#f5f5f5")
    button_frame.pack(pady=10)
    
    def no_restrictions():
        show_confirmation()
    
    def yes_restrictions():
        show_restrictions_input()
    
    yes_btn = ttk.Button(button_frame, text="YES", style="Primary.TButton",
                        command=yes_restrictions)
    yes_btn.pack(side="left", padx=10)
    
    no_btn = ttk.Button(button_frame, text="NO", style="Primary.TButton",
                       command=no_restrictions)
    no_btn.pack(side="left", padx=10)

def show_restrictions_input():
    """Show input for dietary restrictions"""
    clear_frame()
    
    title = ttk.Label(current_frame, text="Dietary Restrictions", style="Header.TLabel")
    title.pack(pady=20)
    
    instruction = ttk.Label(current_frame, 
                           text="Tell us about your dietary restrictions so we can adjust your meal:",
                           style="Normal.TLabel")
    instruction.pack(pady=10)
    
    global client_restriction
    restrictions_text = tk.Text(current_frame, height=4, width=50, font=("Arial", 11))
    restrictions_text.pack(pady=20, padx=20)
    
    def submit_restrictions():
        global client_restriction
        client_restriction = restrictions_text.get("1.0", "end-1c").strip().upper()
        if client_restriction:
            show_order_summary()
        else:
            messagebox.showwarning("Input Required", "Please enter your dietary restrictions")
    
    submit_btn = ttk.Button(current_frame, text="Submit Restrictions", style="Primary.TButton",
                           command=submit_restrictions)
    submit_btn.pack(pady=10)

def show_order_summary():
    """Show order summary before confirmation"""
    clear_frame()
    
    title = ttk.Label(current_frame, text="Order Summary", style="Header.TLabel")
    title.pack(pady=20)
    
    # Order details frame
    details_frame = tk.Frame(current_frame, bg="#ecf0f1", relief="ridge", bd=2)
    details_frame.pack(pady=20, padx=50, fill="x")
    
    details = [
        ("Customer:", name),
        ("Order:", f"{numOfPlates} plates of {order}"),
        ("Total:", f"${total}"),
    ]
    
    if client_restriction:
        details.append(("Dietary Restrictions:", client_restriction))
    
    for label, value in details:
        item_frame = tk.Frame(details_frame, bg="#ecf0f1")
        item_frame.pack(fill="x", padx=20, pady=10)
        
        label_widget = tk.Label(item_frame, text=label, font=("Arial", 12, "bold"), 
                               bg="#ecf0f1", fg="#2c3e50", width=20, anchor="w")
        label_widget.pack(side="left")
        
        value_widget = tk.Label(item_frame, text=value, font=("Arial", 12), 
                               bg="#ecf0f1", fg="#34495e")
        value_widget.pack(side="left", padx=10)
    
    show_confirmation()

def show_confirmation():
    """Show final confirmation"""
    clear_frame()
    
    title = ttk.Label(current_frame, text="Confirm Your Order", style="Header.TLabel")
    title.pack(pady=30)
    
    summary = ttk.Label(current_frame, 
                       text=f"Total amount: ${total}",
                       style="Normal.TLabel")
    summary.pack(pady=10)
    
    if client_restriction:
        restrictions_label = ttk.Label(current_frame, 
                                      text=f"Dietary restrictions noted: {client_restriction}",
                                      style="Normal.TLabel")
        restrictions_label.pack(pady=10)
    
    question = ttk.Label(current_frame, text="Do you confirm your order?", 
                        style="Normal.TLabel")
    question.pack(pady=30)
    
    # Button frame
    button_frame = tk.Frame(current_frame, bg="#f5f5f5")
    button_frame.pack(pady=10)
    
    def confirm_order():
        show_thank_you()
    
    def cancel_order():
        show_cancel()
    
    yes_btn = ttk.Button(button_frame, text="CONFIRM ORDER", style="Success.TButton",
                        command=confirm_order)
    yes_btn.pack(side="left", padx=10)
    
    no_btn = ttk.Button(button_frame, text="CANCEL", style="Danger.TButton",
                       command=cancel_order)
    no_btn.pack(side="left", padx=10)

def show_thank_you():
    """Show thank you message"""
    clear_frame()
    
    title = ttk.Label(current_frame, text="Order Confirmed!", style="Success.TLabel")
    title.pack(pady=30)
    
    message = ttk.Label(current_frame, 
                       text="Sounds good, we'll have that ready in a few moments.",
                       style="Normal.TLabel")
    message.pack(pady=10)
    
    thank_you = ttk.Label(current_frame, 
                         text=f"Thank you for eating with us, {name}!",
                         style="Header.TLabel")
    thank_you.pack(pady=20)
    
    tk.Button(current_frame, text="Exit", font=("Arial", 12), bg="#3498db", fg="white",
             padx=20, pady=10, command=root.quit).pack(pady=30)

def show_cancel():
    """Show order cancelled message"""
    clear_frame()
    
    title = ttk.Label(current_frame, text="Order Cancelled", style="Warning.TLabel")
    title.pack(pady=30)
    
    message = ttk.Label(current_frame, 
                       text="Please restart your order when you're ready.",
                       style="Normal.TLabel")
    message.pack(pady=20)
    
    restart_btn = ttk.Button(current_frame, text="Restart Order", style="Primary.TButton",
                            command=show_welcome)
    restart_btn.pack(pady=20)

def show_exit(message):
    """Show exit message"""
    clear_frame()
    
    warning = ttk.Label(current_frame, text=message, style="Warning.TLabel")
    warning.pack(pady=50)
    
    tk.Button(current_frame, text="Exit", font=("Arial", 12), bg="#e74c3c", fg="white",
             padx=20, pady=10, command=root.quit).pack(pady=30)

# Start the application
show_welcome()

# Run the main loop
root.mainloop()