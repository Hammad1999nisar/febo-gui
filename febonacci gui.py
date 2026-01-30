import tkinter as tk  #  library for GUI development

# Function to generate Fibonacci sequence
def fibonacci(n):
    if n <= 0:
        return []  # Return empty list if n is non positive
    fibs = [0, 1]  # Initialize first two Fibonacci numbers
    for i in range(2, n):
        fibs.append(fibs[-1] + fibs[-2])  
    return fibs[:n]  

# Function to handle button click and display Fibonacci sequence
def show_fibonacci():
    try:
        n = int(entry.get())  
        result = fibonacci(n)  
        # Display sequence 
        output.config(text=", ".join(str(x) for x in result))
    except ValueError:
        # Show error
        output.config(text="Please enter a valid integer.")

# Create main application window
root = tk.Tk()
root.title("Fibonacci Calculator")  # Set window title


label = tk.Label(root, text="Enter number of Fibonacci terms:")
label.pack()

# Entry field for user input
entry = tk.Entry(root)
entry.pack()

# Button to calculate and show Fibonacci sequence
button = tk.Button(root, text="Show Fibonacci", command=show_fibonacci)
button.pack()

# Label to display output 
output = tk.Label(root, text="")
output.pack()

# Start the GUI 
root.mainloop()
