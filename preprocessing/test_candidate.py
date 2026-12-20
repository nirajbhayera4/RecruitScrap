from preprocessing.data_cleaning import (handle_missing_values, remove_whitespace, remove_duplicates
)
candidate = [
    
    {"username": "john123", "name": "John"},
    {"username": "alex456", "name": "Alex"},
    {"username": "john123", "name": "John"}
]



print(remove_duplicates(candidate))

