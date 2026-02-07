from tkinter import *


class Window:
    '''
    Class: Window -  is to initualize the creation of a workspace for a GUI. 
        Dict:frameMap - configures the alignment of the frames. Breaks them into rows and columns
        list:colcode - assigns colors to frames one-to-one, in accending order  
    
    '''

    def __init__(self, frameMap: dict, colCode: list):

        self.colCode = colCode
        self.frameMap = frameMap

        # Create root window
        self.root = Tk()
        self.root.title("Dynamic Grid")
        self.root.geometry('1000x700')
        self.frame = [[None for _ in range(len(self.frameMap))] for _ in range(len(self.frameMap))]

        # Setup frames and grid
        self.frameSet()
        
        self.filler()

    def start(self):
        self.root.mainloop()   


    def frameSet(self):
        '''
        Create frames based on frameMap and colCode
        
        '''
        self.frames = []
          # Store frame references for later use

        for key, (column, row) in self.frameMap.items():
            color = self.colCode[key - 1 % len(self.colCode)]  # Cycle colors if there are more frames than colors
            frame = Frame(self.root, bg=color)
            frame.grid(row=row, column=column, sticky="NSEW")
            self.frames.append(frame)
            print(self.frames)

        self.listed_frames = []
        for key, pos in self.frameMap.items():
            self.listed_frames.append(pos)

        self.root.after(100, self.print_dimensions) # calls the height and width after rendered
        # want this to update the values.
        return self.frame

    def filler(self):
        """Configure rows and columns to resize dynamically."""
        self.columns = set(column for column, _ in self.frameMap.values())
        self.rows = set(row for _, row in self.frameMap.values())
        self.dimensions = (len(self.columns), len(self.rows))
        print(f"self.columns,{self.columns}:{self.dimensions[0]}  self.rows,{self.rows}:{self.dimensions[1]}")        

        #More intuitive
        def apart():
            for col in self.columns:
                self.root.columnconfigure(col, weight = 1 )
            for row in self.rows:
                self.root.rowconfigure(row, weight = 1)

        def filling():

            x = self.dimensions[0] * self.dimensions[1]
            y = abs( x / self.dimensions[0])
            
            dict = {}
            for column, row in self.listed_frames:
                if column not in dict.keys():
                    queue: list = [row]
                    dict[column] = queue
                elif (column, row) in self.listed_frames:
                    queue.append(row)
                    dict[column] = queue
            colconf = {col: rows[:] for col, rows in dict.items()}
            
            for col, rows in dict.items():
                dict[col] = len(rows)
                  
            while min(dict.values()) < y:   
                left = int(y - (min(dict.values()) - 1))

                reverseMap = {v: k for k, v in self.frameMap.items()}
                reverseDict = {v: k for k, v in dict.items()}

                column = reverseDict[min(dict.values())]
                print(column)
                rows = colconf[column]
                position = []
                for i in range(len(rows)):
                    position.append((column,rows[i]))
                    print(position)
                for p in position:
                    frame = self.frames[reverseMap[(p)] - 1 ] 
                    frame.grid(rowspan= left)
                del dict[column]


                
        filling()
        apart()

        
    def frame_info(self):   
        print(self.frames)


    def print_dimensions(self):
        """Print the dimensions of the frames after rendering."""
        for i, frame in enumerate(self.frames):
            width = frame.winfo_width()
            height = frame.winfo_height()
            print(f"Frame {i + 1}: W={width}, H={height} P={self.frameMap[i + 1]},")



    
