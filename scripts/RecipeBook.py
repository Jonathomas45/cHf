import pandas as pd
import os
from Style import *
from DataComm import *

class formation:

    def __init__(self):
        # Declares path to location of datasets folder
        path = "datasets"
        
        #list of datasets 
        
        for name in os.listdir(path):
            file_path = os.path.join(path, name)
            df = pd.read_csv(file_path)

            self.headers = pd.read_csv(file_path, nrows=0).columns.tolist()
            raw_data = list(df.itertuples(index=False, name=None))
        print(self.headers)
        
           

        #Cleaning the data need pandas

    def Cleansing(self):
        df = pd.read_csv('datasets/recipes.csv')
        
        recipes = {}
        for h in self.headers:
            recipes[h] = df[h].to_list()
            names = recipes['recipe_name']
            
        return print(names)
    
    # Temp initiation of list for the meal names.
    #print(f"length of recipes: {len(recipes)}:Recipes[0] -> {recipes[0]}")
    # i = 0
    # meal_names = set()
    # while i < len(recipes):
    #     meal = recipes[i]['recipe_name']
    #     meal_names.add(f'{i}, {meal}')
    #     i += 1
    #print(f"length of recipes: {len(meal_names)}")

class Structure:
    '''
    I want the structure class to build out to make the headers:
    recipe_name:
    total_time:
    ingredients:
    nutrition: 

    Readable as a presenation 
    '''
    
    def __init__(self, recipe_name: str = None):
        '''
            uses string of recipe_name variable to validate it and index it from meal_names. 
        
        '''
        headers = formation.headers
        meal_names = formation.meal_names

        self.intro_view = [h for h in headers] #
        self.recipe_name = recipe_name 
    
        if self.recipe_name in meal_names:
            try:
                self.meal_index = meal_names.index(self.recipe_name)
                self.snap(self.recipe_name, self.meal_index)
                self.display()
            except AttributeError:
                print(f"The meal index is: {self.meal_index}")
           
        else:
            print(self.recipe_name +" is not in our recipe book")
            
        
       
    def snap(self,name, index):
        self.name = name
        self.index = index
        self.capture = [self.name, self.index]
        #print("Snap")
        
     

    def display(self):
        '''
        The display function captures the intro_view list of headers to display
        a readable description of the recipe. 
        '''
      

        
        for header in self.intro_view:
            string = str(recipes[self.meal_index][header])
            if header in "ingredients nutrition directions timing":
                
                Cleanup.indent(header, string)
            else:
                print(header.capitalize()+': '+ string.center(50, '='))
                
if __name__ == "__main__":
    formation = formation()
    formation.Cleansing()


