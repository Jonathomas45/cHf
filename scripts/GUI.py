from tkinter import *
from tkinter import ttk
from tkinter import filedialog

import RecipeBook
import pandas as pd


root = Tk()
root.title("Recipe Manager")
root.geometry('1000x700')    

frame2 = Frame(root, height= 50, bg="green", relief= "raised")
frame1 = Frame(root, height= 50, bg="purple", relief= "sunken")

frame1.grid(row= 1, column= 0, sticky= "nesw")
frame2.grid(row= 1, column= 1, sticky= "nesw")



label = Label(root, text= "Welcome to cHf", width= 50, font= ('arial', 22, "bold")).grid(row= 0, columnspan= 2)
label2 = Label(frame2, text= "Duplicates", font= ('arial', 22, "bold")).pack(fill = "x", side= "top")

def browseFiles():
    filename = filedialog.askopenfilename(initialdir = "datasets", title = "Select a Data Set")
    return filename

root.grid_columnconfigure(0, weight= 90)
root.grid_columnconfigure(1, weight= 10)
root.grid_rowconfigure(1, weight= 1)

mainframe = RecipeBook.RB(browseFiles())
recipes = mainframe.dataframe

class recipe_table:
    
    def __init__(self, recipes):
        self.recipes = recipes

        self.tbl_headers =  list(recipes.columns)
        self.table = ttk.Treeview(frame1, columns=self.tbl_headers, show="headings", )
        hbar = ttk.Scrollbar(frame1, orient= "horizontal", command= self.table.xview)

        
        self.table.configure(xscrollcommand= hbar.set)
        self.table.pack(expand= True, fill= 'both')
        hbar.pack(side= "bottom", fill= "x")  
        self.row_set()
        for h in self.tbl_headers:
            self.table.heading(h, text= h)        
            self.table.column(h, anchor="center", stretch= False)
        
    def row_set(self, data = recipes):
        for i in range(len(data.index)):
            row = tuple(data.iloc[i-1])
            self.table.insert(parent= '',index= i, value= row)
 
    

tbl = recipe_table(recipes)

def change_queue():
    mainframe.dataCycle()
    tbl.row_set()


    
    def table_refresh():
        
        meta = mainframe.meta_recipes
        print(meta)
        tbl.table.configure(columns = list(meta["recipe_name"].columns), show= "headings")
        tbl.row_set(meta["recipe_name"])

    name_data = Button(frame2, relief= "raised", text= "Name Data", command= table_refresh)
    name_data.pack(fill= "x")

Stylebutton = Button(frame2, relief= "raised", text= "Style Execute...", command= change_queue)
Stylebutton.pack(fill= "x")


   

frame1.pack_propagate(False)

root.mainloop()

if __name__ == '__main__':
    pass