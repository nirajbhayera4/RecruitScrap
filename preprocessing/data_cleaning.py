#data cleaning 
# we can remove whitespace, handle missing values, remove duplicates
def handle_missing_values(candidate):
    
    for key, value in candidate.items():
        
        if value is None or value =="":
            candidate[key]=None
        
    return candidate
    
def remove_whitespace(candidate):
    for key, value in candidate.items():
        
        if value is isinstance(value,str):
            candidate[key]=value.strip()
    return candidate