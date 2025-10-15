
from util import update_emission_data
import pprint
import json

def emission_factor(MY, DMI): #Beräknar utsläppsfaktor för ensetrisk jäsning
    EF = MY * DMI * 365.0 / 1000
    print("EF_F", EF)
    return EF


def total_fermentation_emission(animal): #Beräknar totala utsläpp för ett djur
    num_animals = animal['count']
    my = animal['MY']
    dmi = animal['DMI']
    EF = emission_factor(my, dmi)
    return EF*num_animals   

def calculate_fermentation_emissions(farms): #Beräknar totala utsläpp för ett lantbruk
    farm_fermentation_emissions = []
    for farm in farms:
        total_emissions = 0
        for animal in farm['animals']:
            ch4 = total_fermentation_emission(animal)
            total_emissions += ch4
        farm_fermentation_emissions.append({farm['name'] : total_emissions})
    return farm_fermentation_emissions
    
