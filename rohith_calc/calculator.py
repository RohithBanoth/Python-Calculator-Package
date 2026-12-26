def add(first_number:int|float,second_number:int|float)-> int|float:
    """
    This fucntions takes two numbers as inputs , the itnputs can be int or float,
    perfroms addition and returns the sum as an integer or float
    """
    try:
        if not isinstance(first_number,(int,float)) or not isinstance(second_number,(int,float)):
            raise TypeError("Both inputs must be integers or floats")
        result=first_number+second_number
        return result
    except TypeError as error:
        print(f"TypeError at addition: {error}")
        return None
def subtract(first_number: int | float,second_number : int | float)-> int|float:
    """
    This fucntions takes two numbers as inputs , the itnputs can be int or float,
    performs substraction and returns the difference as integer or float
    """
    if isinstance(first_number,(int,float)) and isinstance(second_number,(int,float)):
        result=first_number-second_number
        return result
    raise TypeError("Both inputs must be integers or floats")

def multiply(first_number:int|float,second_number:int|float):
    """
    This functions takes two numbers as inputs, performs multiplication
    and returns the product as an integer or float
    """
    if isinstance(first_number,(int,float)) and isinstance(second_number,(int,float)):
        result=first_number*second_number
    raise TypeError("Both inputs must be integers or floats")

def divide(dividend : int | float, divisor: int | float) -> float:
    """
    This function takes a dividend and divisor as inputs,
    performs division and returns quotients as float
    """ 
    if isinstance(dividend,(int,float)) and isinstance(divisor,(int,float)):
        if divisor==0:
            raise ValueError("Cannot divide by zero")
        result=dividend/divisor
        return result
    raise TypeError("Both inputs must be integers or floats")
def percentage(value: int|float,percentage_value: int|float)-> float:
    """
    This functions takes the value and percentage_value as inputs,
    calculated the percentage amount and returns it as float.
    """
    
    if isinstance(value,(int,float)) and  isinstance(percentage_value,(int,float)):
        result =(value*percentage_value)/100
        return result
    raise TypeError("Both inputs must be integers or floats")

add(10,"100")