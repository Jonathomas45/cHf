import requests
from bs4 import BeautifulSoup
import re


URL = input("What Url do you want to scrape? ") 

URL = "https://littlesunnykitchen.com/rasta-pasta/#wprm-recipe-container-13953" 
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36'
}

response = requests.get(URL, headers=headers)
text = response.text



def runloop(response):
    print(f"Response status code: {str(response)}")

    soup = BeautifulSoup(text, 'html.parser')

    recipe = soup.find(class_= "wprm-recipe-container")

    def ingredentsFetch():
        '''
        Retrieves the ingredents from the webpage returns ingredents key:(Ingredent name), value:(ingredent amount and unit, list)
        '''
        ingredents_raw = recipe.find_all("li", class_ = re.compile("wprm-recipe-ingredient"))
        print(f"Length of ingredents_raw: __{len(ingredents_raw)}__")
        ingredents = {}

        def unit_Synth(measurement: dict):
            '''
            will combine the measurement and a unit (measurement: 2 | unit: tablespoons -> "2 Tablespoons")
            '''
            amounts = measurement["amount"]  
            units = measurement["unit"]     
            list = []
            
            #print(f'unit_synth; Number of {measurement["name"][0]} Measurements: {len(amounts)},{units}')
            if len(units) != len(amounts):
                list.append(amounts[0])
            else:
                for i in range(len(units)):       
                    amount: str = amounts[i]
                    unit: str  = units[i]
                    list.append(amount + " " + unit)
                    i += 1

            return list

        
        for li in ingredents_raw:
            attrs = {'name': [], 'amount':[], 'unit':[]}
            for a in attrs.keys(): # a = name, amount, unit   
                attrs_raw = li.find_all('span', class_ = re.compile(f"wprm-recipe-ingredient-{a}$")) 
                # grabs all attributes, in attrs, of an ingredent               

                for att in attrs_raw:
                    #print(f'att = {att.string} (None = {att.string == None})')
                
                    if att.string == None: # this is a found alterative of grabbing the name of the recipe
                        att = attrs_raw[attrs_raw.index(att)].find('strong')
                        attrs[a].append(att.string)
                    else:
                        attrs[a].append(att.string)

            ingredents[attrs["name"][0]] = unit_Synth(attrs)
            # print(ingredents)
            # input('Click enter!')

        return ingredents
    
    def instructionsFetch():
        '''
        Retrieves the instructions from the webpage returns instructions key:(instructions index), value:(instructions string)
        '''
        instructions_raw = recipe.find_all("div", class_ = re.compile("wprm-recipe-instruction-text"))
        print(f"Length of intructions_raw: __{len(instructions_raw)}__")
        instructions = {}


        for inst in instructions_raw:
            i = instructions_raw.index(inst)
            if inst.string == None: # this is a found alterative of grabbing the name of the recipe
                inst = instructions_raw[i].find('span')
                instructions[i] = inst.string
            else:
                instructions[i] = inst.string
        return instructions

    ingredents_list = ingredentsFetch()
    instructions_list = instructionsFetch()

    print('Ingredents:')
    for ingredent in ingredents_list.keys():
        print(f"\t{ingredent} = {ingredents_list[ingredent]}")
    print('Instructions:')
    for instruct in instructions_list.keys():
        print(f" \tStep {instruct + 1}. {instructions_list[instruct]}")

    
    input('Click enter!')
    

if __name__ == "__main__":
    runloop(response) 


 



