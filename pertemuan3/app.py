# # perbedaan tipe data mutable dan immutable

#     #! mutable adalah tipe data yang dapat diubah
#     print("=======================")
#     print("LIST")
#     list_mutable = [1, 2, 3, 4, 5]
#     list_mutable.append(6)
#     print(list_mutable)

#     #? immutable adalah tipe data yang tidak dapat diubah
#     print("\n=======================")
#     print("T U P L E")
#     try:
#         tuple_immutable = ("kiwi", "orange", "apple")
#         tuple_immutable.append(6) #! ini akan error karna tuple tidak dapat diubah
#     except Exception as e:
#         print("=============[ERROR]===========")
#         print("Tuple tidak dapat diubah karna immutable")
#         print("Trace: ", e)
#     finally:
#         print("ISI TUPLE: ", tuple_immutable)


#declare int, float, str, bool
int_data = 7777777
float_data = 31.4
str_data = "Ini Stringg coyy"
bool_data = True

print(int_data, type(int_data))
print(float_data, type(float_data))
print(str_data, type(str_data))
print(bool_data, type(bool_data))


# #sample list dan tuple
# list_sample = [1, 2, 3, 4, 5]
# tuple_sample = (1, 2, 3, 4, 5)
