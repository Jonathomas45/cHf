import re
from spacy.matcher import Matcher
import en_core_web_sm
nlp = en_core_web_sm.load(disable= ['ner'])
matcher = Matcher(nlp.vocab)
import pandas as pd
import RecipeBook




class isolateWords:
    
    def commit(self, attr_docs: object, heading: str, patterns: list):

        for pattern_name in patterns.keys():
            matcher.add(pattern_name, [patterns[pattern_name]])

        matcherlist = {"old_name": [], "sent_structure": [], "pattern": []}
        for i, doc in enumerate(attr_docs):

            sentence_structure = " ".join(token.dep_ for token in doc)

            matches = matcher(doc, as_spans= True)
            value = max(matches ,key=len)

            self.recipes.loc[i, heading] = value.text

            matcherlist["old_name"].append(doc.text)
            matcherlist["sent_structure"].append(sentence_structure)
            matcherlist["pattern"].append(nlp.vocab[value.label].text)
        matcherlist = pd.DataFrame(matcherlist)
        self.metadata[heading] = matcherlist

    def names(self, name_docs, heading):
        print("Running isolateWords.names Now.....")

        patterns = {
            "ROOT_ONLY": [
                {"DEP": "ROOT"}
            ],
            "ROOT_DOBJ": [
                {"DEP": "ROOT"},
                {"DEP": "dobj"}
            ],
            "ROOT_AMOD": [
                {"DEP": "ROOT"},
                {"DEP": "amod"}
            ],
            "AMOD_ROOT": [
                {"DEP": "amod"},
                {"DEP": "ROOT"}
            ],
            "ROOT_ADVMOD": [
                {"DEP": "ROOT"},
                {"DEP": "advmod"}
            ],
            "DOUBLE_AMOD_ROOT": [
                {"DEP": "amod"},
                {"DEP": "amod"},
                {"DEP": "ROOT"}
            ],
            "COMPOUND_NSUBJ_ROOT": [
                {"DEP": "compound"},
                {"DEP": "nsubj"},
                {"DEP": "ROOT"}
            ],
            "COMPOUND_ROOT": [
                {"DEP": "compound"},
                {"DEP": "ROOT"}
            ],
            "COMPOUND_PUNCT_COMPOUND_ROOT": [
                {"DEP": "compound"},
                {"DEP": "punct"},
                {"DEP": "compound"},
                {"DEP": "ROOT"}
            ],
            "DOUBLE_COMPOUND": [
                {"DEP": "compound"},
                {"DEP": "compound"}
            ],
            "DOUBLE_COMPOUND_ROOT": [
                {"DEP": "compound"},
                {"DEP": "compound"},
                {"DEP": "ROOT"}
            ],
            "NPADVMOD_PUNCT_AMOD_ROOT": [
                {"DEP": "npadvmod"},
                {"DEP": "punct"},
                {"DEP": "amod"},
                {"DEP": "ROOT"}
            ],
            "COMPOUND_AMOD_ROOT": [
                {"DEP": "compound"},
                {"DEP": "amod"},
                {"DEP": "ROOT"}
            ],
            "ROOT_PUNCT_CONJ_CC_CONJ_APPOS": [
                {"DEP": "ROOT"},
                {"DEP": "punct"},
                {"DEP": "conj"},
                {"DEP": "cc"},
                {"DEP": "conj"},
                {"DEP": "appos"}
            ],
            "PUNCT_CONJ_CC_CONJ_ROOT": [
                {"DEP": "punct"},
                {"DEP": "conj"},
                {"DEP": "cc"},
                {"DEP": "conj"},
                {"DEP": "ROOT"}
            ]
        }

        self.commit(name_docs, heading, patterns)
        
    def cooking(self, cook_docs, heading):
        print(f"Running isolateWords.cooking({heading}) Now.....")
        cook_docs
    
    def nutrition_data(self, nutrData_docs, heading):
        print(f"Running isolateWords.nutrition_data({heading}) Now.....")
        nutrData_docs

    def food_info(self, foodInfo_docs, heading):
        print(f"Running isolateWords.food_info({heading}) Now.....")
        foodInfo_docs



    def __init__(self, recipes):
        self.recipes = recipes
        self.metadata = {}
        self.normalizer = {
            "recipe_name": self.names,
            "prep_time": self.food_info,
            "cook_time": self.food_info,
            "total_time": self.food_info,
            "servings": self.nutrition_data,
            "yield": self.nutrition_data,
            "ingredients": self.cooking,
            "directions": self.cooking,
            "rating": self.food_info,
            "url": self.food_info,
            "cuisine_path": self.food_info,
            "nutrition": self.nutrition_data,
            "timing": self.food_info,
            "img_src": self.food_info,  
            }

        print("Running isolateWords Now.....")
        for key in self.recipes.keys():

            """Work Around for recipes_index column"""
            if key != "recipe_ID":
                attr_list = [str(attr) for attr in list(self.recipes[key])]
                attr_docs = list(nlp.pipe(attr_list, batch_size= 1000))
                self.normalizer[str(key)](attr_docs, key)
            



exempt = [
    "sliced", "diced", 'peeled', 'cored', 'melted', "thawed", 
    "quartered", "lightly", "beaten", "chopped", "drained", "divided", "thinly"
    ]

#ennumerating ingredients & nutrition

class Cleanup:

    def __init__(self, recipes: dict):
        self.recipes = recipes
     
        self.compare = {}
        NewDict = {}

        isolateWords(recipes)
        return self.sample

    def indent(header: str, string: str):
        """
            Uses the string of a header and styles it to be indented for every next item.
        """
        # this is AI junk need to to replace this process everything to 
        pattern = r'[^.!?\s][^.!?]*(?:[.!?](?!\s|$)[^.!?]*)*[.!?]?'


        hl = header.capitalize()
        if header == 'directions':
            string = string.replace("\n", " ")
            tokens: list = re.findall(pattern, string)
            print(f"{hl}: ")
            for st in tokens:
                print(f'\t Step {tokens.index(st)+1}. {st}')
        else: 
            pattern = r",\s*(?=(" + "|".join(re.escape(word) for word in exempt) + r"))"
            cleaned = re.sub(pattern, " ", string)
            final = re.sub(r",\s*", "\n\t", cleaned)
            print(f"{hl}: \n\t{final}")

if __name__ == "__main__":
    
    mainframe = RecipeBook.RB("datasets/recipes.csv")
    recipes = mainframe.dataframe
    
    isolateWords(recipes)


    
 
 



        





