from reports import MedianCoffee
from extract import extract_median_coffee, median_coffee_list

def test_median_coffee():
    median_coffee = MedianCoffee('test',[200, 240, 260, 600])
    assert median_coffee.measure == 250

def test_extract_from_list():
    list_extracted = [{'student':'just another','coffee_spent':'500'},
                      {'student':'just another','coffee_spent':'400'},
                      {'student':'one', 'coffee_spent':'500'}]
    assert (extract_median_coffee(list_extracted) == [ {'name':'just another','coffee':[500,400]},{'name': 'one','coffee':[500]}]) or (extract_median_coffee(list_extracted) == [ {'name': 'one','coffee':[500]},{'name':'just another','coffee':[500,400]}])
    
def test_median_coffee_list():
    list_extracted = [{'name': 'just another', 'coffee':[500,400,300,200]},{'name':'one','coffee':[500,400,300]}]
    list_median_coffee = median_coffee_list(list_extracted)
    list_assertion = []
    list_assertion.append(MedianCoffee('just another', [500,400,300,200]))
    list_assertion.append(MedianCoffee('one',[500,400,300]))
    
    assert list_median_coffee == list_assertion