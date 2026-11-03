# This is an example  of execution of the code from RecipeBook
# recipe names  are in datasets/meal_names.csv
import scripts.RecipeBook  as RB
var = input("What meal do you want?: ") # this was made to help with stylistic views of the data to understand and prep
print()
names = RB.Formation().Cleansing()
if var in names:
    i = names.index(var)
    RB.Structure(var, i).display() 





