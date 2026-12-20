#here we will create 2 functions 
#1 for search the public repo based on a skill and location 
#2 fetch details from that repo of a particular user 

import requests
import os 
from dotenv import load_dotenv
load_dotenv()

GITHUB_API_URL = "https://api.github.com" #base URL

def get_headers(): # this function creates the HTTP headers that we send along with our API request 
    token=os.getenv("GITHUB_API_TOKEN")
    
    headers={
        "Accept":"application/vnd.github.+json",
    }
    if token and token!="your_github_token_here":
        headers["Authorization"]=f"Bearer {token}" # this tells that our request is authenticated 
        
    return headers


def search_github_users(skill,location=None):
    query=f"language:{skill}"
    
    if location:
        query+=f" location:{location}"
    url=f"{GITHUB_API_URL}/search/users" # responsible for searching the URL
    
    params={
        "q":query,
        "per_page":10
    }
    response=requests.get(
        url,
        headers=get_headers(),
        params=params,
        timeout=15
    )
    
    response.raise_for_status()
    
    return response.json().get("items",[])

def get_github_user_details(username):
    url=f"{GITHUB_API_URL}/users/{username}"
    response=requests.get(
        url,
        headers=get_headers(),
        timeout=15
    )
    
    response.raise_for_status()
    
    data=response.json()
    
    return{
        "username":data.get("login"),
        "name":data.get("name"),
        "bio":data.get("bio"),
        "location":data.get("location"),
        "email":data.get("email"),
        "created_at":data.get("created_at"),
        "updated_at":data.get("updated_at"),
        "repos_url":data.get("repos_url"),
    }