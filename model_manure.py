from util import update_emission_data
import pprint
import json


def calculate_VS(GE, DE, UE, ASH): #Beräknar VS organisk konstitution av gödseln

    VS = ((GE * (1 - DE/100)) + UE * GE) * (1 - ASH) / 18.45
    print("VS", VS)
    return VS


def total_manure_emission(animal):#Beräknar utsläppsfaktor och totala utsläpp för gödselutsläpp för ett djur

    num_animals = animal['count']
    ge = animal['GE']
    de = animal['DE']
    ue = animal['UE']
    ash = animal['ASH']
    systems = animal['manure_systems']
    
    VS = calculate_VS(ge, de, ue, ash)

    total_ch4 = 0
    for system in systems:
        b0 = system['B0']
        mcf = system['MCF']
        fraction = system['fraction']
        ch4 = num_animals * VS * b0 * mcf/ 100 * fraction * 365 * 0.67
        total_ch4 += ch4
    print("EF_M", total_ch4/num_animals)
    return total_ch4


def calculate_manure_emissions(farms): #Beräknar totala utsläpp för gödselutsläpp för ett lantbruk
    
    farm_manure_emissions = []
    for farm in farms:
        total_emissions = 0
        for animal in farm['animals']:
            ch4 = total_manure_emission(animal)
            total_emissions += ch4
        farm_manure_emissions.append({farm['name'] : total_emissions})
        
    return farm_manure_emissions
    

