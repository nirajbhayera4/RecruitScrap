from sourcing.github_api import (
    search_github_users,
    get_github_user_details
)

try:
    users=search_github_users(
        skill="python",
        location="india"
    )
    print(f"Found {len(users)} Github profiles \n")
    
    for user in users:
        #for multiple github profiles 
        profile=get_github_user_details(user.get("login"))
        print(profile)
        print("-"*50)
        
except Exception as error:
    print("Something went wrong",error)
