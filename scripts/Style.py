import re
from spacy.matcher import Matcher
import en_core_web_sm
nlp = en_core_web_sm.load()
import pandas as pd


def function(text, c):

    doc = nlp(text)
    
    print(f'fuction.doc = {doc}')
    word = doc.text
    wlen = len(word)
    #print(l)
    if wlen > c:
        c = wlen
    else:
        pass
    return c

    # for token in doc[:1]:
    #     print(token)
    # matcher = Matcher(nlp.vocab)
    # pattern = []

def isolateWords(string):
    pattern = re.compile(r"\b\w+(?:'\w+)?\b")
    matches = re.findall(pattern, string)
    name_raw = []
    print(f"isolateWords.matches = {matches}")
    for match in matches:
        doc = nlp(match) 
        name_raw.extend([token.text for token in doc if token.pos_ in ["NOUN", "PROPN"]])
        
    print(f"isolateWords.name_raw = {name_raw}")
    lchar = name_raw.pop(-1)
    temp = ""
    for name in name_raw:
        temp = temp+f"{name} "
    name = temp+lchar
    return print(name)

exempt = [
    "sliced", "diced", 'peeled', 'cored', 'melted', "thawed", 
    "quartered", "lightly", "beaten", "chopped", "drained", "divided", "thinly"
    ]

#ennumerating ingredients & nutrition
class Cleanup:

    def __init__(self, recipes: dict):
        self.recipes = recipes
        
        x = input("What header do you want to cleanup?: ")
        x = "recipe_name" #delete after debugging
        top_ten = self.recipes[x][0: 10]
        recipe_len = len(self.recipes[x])

        print(f"{x} has {recipe_len} attributes {type(self.recipes[x])}")
        print(f'Cleanup.recipes.{x}')
        print(type(isolateWords(self.recipes[x][2])))
        for i, att in enumerate(top_ten):
            print(f'\t(Index: {i}, att: {att})')
            #new_att = isolateWords(att)


        # for header in recipes[x]:
        #     print(f'Cleanup.header in recipes = {header}')
            # c = function(header, c)
        # print(c)

    def indent(header, string):
        """
            Uses the string of a header and styles it to be indented for every next item.
        """
        hl = header.capitalize()
        if header == 'directions':
            st = string.replace("\n", '').split('.')
            print(f"{hl}:")
            for s in st:
                print(f'\t Step {st.index(s)+1}. {s}.')
        else:
            pattern = r",\s*(?=(" + "|".join(re.escape(word) for word in exempt) + r"))"
            cleaned = re.sub(pattern, " ", string)
            final = re.sub(r",\s*", "\n\t", cleaned)
            print(f"{hl}: \n\t{final}")

if __name__ == "__main__":
    
    df = pd.read_csv('datasets/recipes.csv')
    headers = pd.read_csv('datasets/recipes.csv', nrows=0).columns.tolist()
    recipes = {}
    for h in headers:
        recipes[h] = df[h].to_list()
    
    #isolateWords("Sarah's Homemade Applesauce")
        
    Cleanup(recipes)
    # print(doc.view1)
    # print(doc.view2)



        





