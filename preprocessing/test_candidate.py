from preprocessing.data_cleaning import handle_missing_values, remove_whitespace

candidate = {
     "username": "john123",
     "name": None,
     "bio": "",
     "location": "India",
     "email": None
}
print(handle_missing_values(remove_whitespace(candidate)))
