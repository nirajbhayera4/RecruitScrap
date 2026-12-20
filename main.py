from sourcing.github_api import (
    search_github_users,
    get_github_user_details
)

from preprocessing.data_cleaning import(
    handle_missing_values,
    remove_whitespace,
    remove_duplicates
)

skill=input("Enter the required skill :")
location=input("Enter the required location :")

try:
    users=search_github_users(
        skill=skill,
        location=location
    )
    print(f"Found {len(users)} Github profiles \n")
    
    candidates=[]
    
    
    for user in users:
        #for multiple github profiles 
        profile=get_github_user_details(user.get("login"))
        
        candidates.append(profile)
        
    cleaned_candidates=[]
    
    for candidate in candidates:
        candidate=handle_missing_values(candidate)
        candidate=remove_whitespace(candidate)
        cleaned_candidates.append(candidate)
        
    cleaned_candidates=remove_duplicates(cleaned_candidates)
    
    print(f"Total candidates : {len(cleaned_candidates)}")
    
    for candidate in cleaned_candidates:
        print(candidate)
        print("-"*50)
        
        
except Exception as error:
    print("Something went wrong",error)
