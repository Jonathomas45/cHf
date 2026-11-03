import pandas as pd
import os
import Style
from DataComm import *

class RB:
    def __init__(self, file: str = None):
        
        try:
            self.dataframe = pd.read_csv(file).reset_index(names= "recipe_ID")

        except ValueError:
            pass

    def dataCycle(self):
        self.processed_data = Style.isolateWords(self.dataframe)
        self.meta_recipes = self.processed_data.metadata
        
   
if __name__ == "__main__":

    mainframe = RB("datasets/recipes.csv")
    recipes = mainframe.dataframe
    def display(r = recipes):
        print(f"{r}\n")

    display()
    frame_refresh = mainframe.dataCycle()
    meta = mainframe.meta_recipes

  