from reports import MedianCoffee
from statistics import median

def extract_median_coffee(list_reader=list):
    set_names = set()
    for item in list_reader:
        try:
            set_names.add(item['student'])
        except KeyError:
            print('key error')
    list_for_name = []
    for item in set_names:
        try:
            list_for_item = [float(x['coffee_spent']) for x in list_reader if x['student'] == item]
            list_for_name.append({'name':item,'coffee':list_for_item})
        except KeyError:
           print('key error')
    return list_for_name

def median_coffee_list(list_names=list):
    list_median_coffee = []
    for item in list_names:
        median_coffee = MedianCoffee(name=item['name'], coffee_list=(item['coffee']))
        list_median_coffee.append(median_coffee)
    return list_median_coffee

