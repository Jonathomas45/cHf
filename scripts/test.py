import pandas as pd
class RB:
    def __init__(self, file: str = None):
        self.recipes = pd.read_csv(file).reset_index(names= "recipe_ID")



list = ["cheese","ham","pame"]


patterns = [
                [{'DEP': 'ROOT'}],
                [{'DEP':'ROOT'}, {'DEP':'dobj'}],
                [{'DEP': 'ROOT'}, {'DEP': 'amod'}],
                [{'DEP': 'amod'}, {'DEP': 'ROOT'}],
                [{'DEP':'ROOT'}, {'DEP':'advmod'}],
                [{'DEP': 'amod'}, {'DEP': 'amod'}, {'DEP': 'ROOT'}],
                [{'DEP':'compound'},{'DEP': 'nsubj'}, {'DEP': 'ROOT'}],
                [{'DEP':'compound'}, {'DEP': 'ROOT'}],
                [{'DEP':'compound'}, {'DEP': 'punct'}, {'DEP':'compound'}, {'DEP': 'ROOT'}],
                [{'DEP': 'compound'}, {'DEP': 'compound'}],
                [{'DEP': 'compound'}, {'DEP': 'compound'}, {'DEP': 'ROOT'}],
                [{'DEP':'npadvmod'}, {'DEP': 'punct'}, {'DEP':'amod'}, {'DEP': 'ROOT'}],
                [{'DEP':'compound'}, {'DEP':'amod'}, {'DEP':'ROOT'}],
                [{'DEP':'ROOT'}, {'DEP':'punct'}, {'DEP':'conj'}, {'DEP':'cc'}, {'DEP':'conj'}, {'DEP':'appos'}],
                [{'DEP':'punct'}, {'DEP':'conj'}, {'DEP':'cc'}, {'DEP':'conj'},{'DEP':'ROOT'}],]