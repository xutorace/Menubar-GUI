from tkinter import *
from tkinter.ttk import *

screen=Tk()
screen.title("menubar")
screen.geometry("450x300")
menubar=Menu(screen)

file=Menu(menubar,tearoff=0)
menubar.add_cascade(label="File",menu=file)
file.add_command(label="New Text File",command=None)
file.add_command(label="New File",command=None)
file.add_command(label="New Window",command=None)
file.add_separator()
file.add_command(label="Open File",command=None)
file.add_command(label="Open Folder",command=None)
file.add_separator()
file.add_command(label="Exit",command=screen.destroy)

edit=Menu(menubar,tearoff=0)
menubar.add_cascade(label="Edit",menu=edit)
edit.add_command(label="Undo",command=None)
edit.add_command(label="Redo",command=None)
edit.add_separator()
edit.add_command(label="Cut",command=None)
edit.add_command(label="Copy",command=None)

view=Menu(menubar,tearoff=0)
menubar.add_cascade(label="View",menu=view)
view.add_command(label="Command Palette",command=None)
view.add_command(label="Open View...",command=None)
view.add_separator()
view.add_command(label="Explorer",command=None)
view.add_command(label="Search",command=None)

screen.config(menu=menubar)
screen.mainloop()