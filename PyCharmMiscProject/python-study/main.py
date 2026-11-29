test_dict = {"user": "Oleg", "age": 21, "country": "Poland"}
copy_test = test_dict.copy()
test_dict.clear ()
print(test_dict)
print (copy_test)

for key, value in copy_test.items():
    print(f"key: {key}, Value: {value}")


wrong_key = copy_test.pop("currency", "key not found")
print (wrong_key)

dict_update = {"new_role":"admin", "salary":10000}
copy_test.update (dict_update)
print (copy_test)
