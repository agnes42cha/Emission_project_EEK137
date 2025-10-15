

from model_manure import calculate_manure_emissions
from model_fermentation import calculate_fermentation_emissions
from util import update_animal_data
from util import update_emission_data
from util import update_manure_system

import json
import argparse
import matplotlib.pyplot as plt


 #Följande functioner beräknar FCM, DMI, GE och lägger in dem i animal_meta_data.json
def calculate_FCM(farms):
    for farm in farms:
        for animal in farm['animals']:
            milk = animal['MILK']
            fat = animal['FAT']
            fcm = 0.035*(0.4324 * milk + 16.216 * fat * milk)
            animal['FCM'] = fcm
    return farms
   

def calculate_DMI(farms):
    for farm in farms:
        for animal in farm['animals']:
            bw = animal['BW']
            fcm = animal['FCM']
            DMI = 0.0185*bw+0.305*fcm
            animal['DMI'] = DMI
    return farms

def calculate_GE(farms):
    for farm in farms:
        for animal in farm['animals']:
            dmi = animal['DMI']
            ge_feed = animal['GE_FEED']
            ge = dmi * ge_feed
            animal['GE'] = ge
    return farms

def run_calculations():
    with open("animal_meta_data.json", "r") as f:
        farms = json.load(f)

    farms = calculate_FCM(farms)
    farms = calculate_DMI(farms)
    farms = calculate_GE(farms)
    
    update_animal_data(farms)
    
    
#Lägger in nuvarande värden för gödsel och jäsningsutsläpp för lantbruk A och B i emission_data.json se sista function i model_manure.py och model_fermentation.py
def run_all_models():
    with open("animal_meta_data.json", "r") as f:
        farms = json.load(f)
        
    manure_emissions = calculate_manure_emissions(farms)
    fermentation_emissions = calculate_fermentation_emissions(farms)
   
    update_emission_data("farm_manure_emissions", manure_emissions)
    update_emission_data("farm_fermentation_emissions", fermentation_emissions)
    
#Hämtar värdet för gödselutsläpp , dict som calculate_manure_emissions outputs
def get_value(farm): 
    with open("animal_meta_data.json", "r") as f:
        farms = json.load(f)
        manure_emissions = calculate_manure_emissions(farms)
    print(manure_emissions) 

    value = 0
    for emission in manure_emissions:
        if farm in emission:
            value = emission[farm]
    return value

#Hämtar värdet på jäsning utsläpp, dict som calculate_manure_emissions outputs
def get_value_f(farm): #Hade kunnat göra bara en get value function där calculate_fermentation_emissions är ett argument
    with open("animal_meta_data.json", "r") as f:
        farms = json.load(f)
        emissions = calculate_fermentation_emissions(farms)
    print(emissions) 

    value = 0
    for emission in emissions:
        if farm in emission:
            value = emission[farm]
    return value

#Följande funktioner skapar plotsen i rapporten
def plot_manure_A_B():
    update_manure_system("Farm A", "Liquid", "fraction" , 0)
    update_manure_system("Farm A", "Dry", "fraction" , 0)
    update_manure_system("Farm A", "Digester", "fraction" , 0)
    update_manure_system("Farm B", "Liquid", "fraction" , 0)
    update_manure_system("Farm B", "Dry", "fraction" , 0)
    update_manure_system("Farm B", "Digester", "fraction" , 0)
    
    
    update_manure_system("Farm A", "Liquid", "fraction" , 0.7)
    update_manure_system("Farm A", "Dry", "fraction" , 0.3)
    
    update_manure_system("Farm B", "Liquid", "fraction" , 0.7)
    update_manure_system("Farm B", "Dry", "fraction" , 0.3)
    
    manure_emissions_A = get_value("Farm A")
    manure_emissions_B = get_value("Farm B")
                
    fig, axs1 = plt.subplots(1, figsize=(10, 3))

    axs1.bar(["Jordbruk A", "Jordbruk B"], [manure_emissions_A, manure_emissions_B], color=["blue", "yellow"])
    axs1.set_title("Totala metanututsläpp för gödselhanteringsinventering")
    axs1.set_ylabel("totalt metanututsläpp (kg CH$_4$ /år)")
    

    plt.tight_layout()
    plt.show()




def plot_manure_A_D():
    update_manure_system("Farm A", "Dry", "fraction" , 0)
    update_manure_system("Farm A", "Digester", "fraction" , 0)
    update_manure_system("Farm A", "Liquid", "fraction" , 1)
    manure_emissions_A_l = get_value("Farm A")
    
    
    update_manure_system("Farm A", "Liquid", "fraction" , 0)
    update_manure_system("Farm A", "Dry", "fraction" , 1)
    manure_emissions_A_d =  get_value("Farm A")
    

    update_manure_system("Farm A", "Liquid", "fraction" , 0)
    update_manure_system("Farm A", "Dry", "fraction" , 0)
    update_manure_system("Farm A", "Digester", "fraction" , 1)
    update_manure_system("Farm A", "Digester", "MCF" , 1) 
    manure_emissions_D_1 =  get_value("Farm A")
    
            
    update_manure_system("Farm A", "Digester", "MCF" , 1.41)
    manure_emissions_D_2 =  get_value("Farm A")
    
            
    update_manure_system("Farm A", "Digester", "MCF" , 3.55)
    manure_emissions_D_3 =  get_value("Farm A")
            
    update_manure_system("Farm A", "Digester", "MCF" , 9.59)
    manure_emissions_D_4 =  get_value("Farm A")
          
 
    update_manure_system("Farm A", "Digester", "MCF" , 10)
    manure_emissions_D_5 =  get_value("Farm A")
           
           
    update_manure_system("Farm A", "Digester", "MCF" , 12.14)
    manure_emissions_D_6 =  get_value("Farm A")
           
          
    

    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    axs[0].bar(["1", "2", "3", "4", "5", "6"],
               [manure_emissions_D_1, manure_emissions_D_2, manure_emissions_D_3,
                manure_emissions_D_4, manure_emissions_D_5, manure_emissions_D_6],
               color="#D81B60")
    axs[0].set_xlabel("Rötkammartyp (1-6)")
    axs[0].set_ylabel("Metanutsläpp (kg CH$_4$/år)")

    
    axs[1].bar(["Rötkammare 1","Torr gödsel", "Blöt gödsel", "Rötkammare 6"],
               [manure_emissions_D_1,manure_emissions_A_d, manure_emissions_A_l, manure_emissions_D_6],
               color=["#D81B60", "#f55d42", "#1E88E5", "#D81B60"])
    axs[1].set_ylabel("Metanutsläpp (kg CH$_4$ /år)")
    plt.show()


def plot_manure_A_F():
    
    update_manure_system("Farm A", "Digester", "fraction" , 0)
    update_manure_system("Farm A", "Liquid", "fraction" , 0)
    update_manure_system("Farm A", "Dry", "fraction" , 0)
    
    mcf_L_fractions = []
    mcf_D_fractions = []
    manure_emissions_l = []
    for i in range(101):
        D = (100-i)/100
        L = i/100
        update_manure_system("Farm A", "Liquid", "fraction" , L)
        update_manure_system("Farm A", "Dry", "fraction" , D)

        with open("animal_meta_data.json", "r") as f:
            farms = json.load(f)
        manure_emissions = calculate_manure_emissions(farms)
        for emission in manure_emissions:
            if "Farm A" in emission:
                emission = emission["Farm A"]
                break
        mcf_L_fractions.append(L)
        mcf_D_fractions.append(D)
        manure_emissions_l.append(emission)
    
    update_manure_system("Farm A", "Digester", "fraction" , 0)
    update_manure_system("Farm A", "Liquid", "fraction" , 1)
    update_manure_system("Farm A", "Dry", "fraction" , 0)
    manure_emissions_A_1 =  get_value("Farm A")
    
    update_manure_system("Farm A", "Liquid", "fraction" , 0)
    update_manure_system("Farm A", "Dry", "fraction" , 1)
    manure_emissions_A_d =  get_value("Farm A")
    
    update_manure_system("Farm A", "Liquid", "fraction" , 0.5)
    update_manure_system("Farm A", "Dry", "fraction" , 0.5)
    manure_emissions_A_d_l =  get_value("Farm A")
    
    
    
    fig, axs = plt.subplots(1, 2, figsize=(10, 3), sharey = True)

    axs[0].plot(manure_emissions_l, label="manure_emission", color="black")
    axs[0].set_title("Gödselutsläpp per andel blött och torrt gödsel")
    axs[0].set_xlabel("Andel blött gödsel (%) ")
    axs[0].set_ylabel("Metanutsläpp (kg CH$_4$ /år)")
    
    axs[1].bar([" 100% Torr", "50% Blöt & Torr", "100% Blöt"],
               [manure_emissions_A_d, manure_emissions_A_d_l, manure_emissions_A_1],
               color=["#f55d42", "#c300ff", "#1E88E5"])
    fig.tight_layout()
    plt.show()
    

def plot_total():

    update_manure_system("Farm A", "Digester", "fraction" , 0)
    update_manure_system("Farm A", "Liquid", "fraction" , 1)
    update_manure_system("Farm A", "Dry", "fraction" , 0)
    manure_emissions_A =  get_value("Farm A")
    fermentation_emissions_A =  get_value_f("Farm A")
    total_emissions_A = fermentation_emissions_A + manure_emissions_A
    
    
    update_manure_system("Farm B", "Digester", "fraction" , 0)
    update_manure_system("Farm B", "Liquid", "fraction" , 1)
    update_manure_system("Farm B", "Dry", "fraction" , 0)
    manure_emissions_B =  get_value("Farm B")
    fermentation_emissions_B =  get_value_f("Farm B")
    total_emissions_B = fermentation_emissions_B + manure_emissions_B
    
    
    fig, axs = plt.subplots(1, 2, figsize=(10, 3), sharey = True)
    
    axs[0].bar(["Blöt gödsel", "Enterisk jäsning", "Total"],[manure_emissions_A, fermentation_emissions_A, total_emissions_A], color=["#1E88E5", "#4800ff", "#fbff00"])
    axs[0].set_title("Jordbruk A")
    axs[0].set_ylabel("Metanututsläpp (kg CH$_4$ /år)")
    
    axs[1].bar(["Blöt gödsel", "Enterisk jäsning", "Total"],[manure_emissions_B, fermentation_emissions_B, total_emissions_B], color=["#1E88E5", "#4800ff", "#fbff00"])
    axs[1].set_title("Jordbruk B")
    fig.tight_layout()
    plt.show()


def plot_total_A():

    update_manure_system("Farm A", "Digester", "fraction" , 0)
    update_manure_system("Farm A", "Liquid", "fraction" , 1)
    update_manure_system("Farm A", "Dry", "fraction" , 0)
    manure_emissions_A =  get_value("Farm A")
    fermentation_emissions_A =  get_value_f("Farm A")
    total_emissions_A = fermentation_emissions_A + manure_emissions_A
    
    update_manure_system("Farm A", "Digester", "MCF" , 1)
    update_manure_system("Farm A", "Digester", "fraction" , 1)
    update_manure_system("Farm A", "Liquid", "fraction" , 0)
    manure_emissions_B =  get_value("Farm A")
    fermentation_emissions_B =  get_value_f("Farm A")
    total_emissions_B = manure_emissions_B + fermentation_emissions_A
   
    
    update_manure_system("Farm A", "Digester", "MCF" , 12.14)
    manure_emissions_D =  get_value("Farm A")
    fermentation_emissions_D =  get_value_f("Farm A")
    total_emissions_D = manure_emissions_D + fermentation_emissions_D
    
    fig, axs = plt.subplots(1, 3, figsize=(12, 3), sharey = True)

    axs[0].bar(["Blöt gödsel", "Enterisk jäsning", "Total"],[manure_emissions_A, fermentation_emissions_A, total_emissions_A], color=["#1E88E5", "#4800ff", "#fbff00"])
    axs[0].set_title("100% Blöt gödsel")
    axs[0].set_ylabel("Metanututsläpp (kg CH$_4$ /år)")
    

    axs[1].bar(["Rötkammare 1", "Enterisk jäsning", "Total"],[manure_emissions_B, fermentation_emissions_B, total_emissions_B], color=["#D81B60", "#4800ff", "#fbff00"])
    axs[1].set_title("Rötkammare 1")
    
    
    axs[2].bar(["Rötkammare 6", "Enterisk jäsning", "Total"],[manure_emissions_D, fermentation_emissions_D, total_emissions_D], color=["#D81B60", "#4800ff", "#fbff00"])
    axs[2].set_title("Rötkammare 6")
    fig.tight_layout()
    plt.show()




if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", choices=["1"])
    parser.add_argument("--cal", choices=["1"])
    parser.add_argument("--pltaf", choices=["1"])
    parser.add_argument("--pltab", choices=["1"])
    parser.add_argument("--pltad", choices=["1"])
    parser.add_argument("--plttot", choices=["1"])
    parser.add_argument("--plttota", choices=["1"])
    args = parser.parse_args()

    if args.run:
        run_all_models()
    if args.cal:
        run_calculations()
    if args.pltaf:
        plot_manure_A_F()
    if args.pltab:
        plot_manure_A_B()
    if args.pltad:
        plot_manure_A_D()
    if args.plttot:
        plot_total()
    if args.plttota:
        plot_total_A()  




