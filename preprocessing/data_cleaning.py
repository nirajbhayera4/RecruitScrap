#data cleaning 
# we can remove whitespace, handle missing values, remove duplicates
def handle_missing_values(candidate):
    
    for key, value in candidate.items():
        
        if value is None or value =="":
            candidate[key]=None
        
    return candidate
    
def remove_whitespace(candidate):
    for key, value in candidate.items():
        
        if isinstance(value,str):
            candidate[key]=value.strip()
    return candidate

def remove_duplicates(candidate):
    seen_usernames=set()
    
    unique_candidates=[]
    
    for candidate in candidate:
        username=candidate.get("username")
        
        if username and username not in seen_usernames:
            seen_usernames.add(username)
            unique_candidates.append(candidate)
            
    return unique_candidates
    