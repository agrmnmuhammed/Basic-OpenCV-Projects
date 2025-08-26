x=10
y=10.5
z=4+5j
print("X:{} and type is {}".format(x,type(x)))

print("Y's value is {} and it is {} ".format(y,type(y)))
print("Z value is {} and it is {}".format(z,type(z)))

print("------------String------------")
print("------------------------------")
first_message="Muhammed"
print(first_message[0:]+ " Oğuzhan Gürbüz")
print(first_message+str(5))
print("---------list---------")
print()
first_list=["oğuz",-5,"mami","mete"]
print(first_list)
print(first_list[:5])

print("----------Tuple---------")
print()
first_tuple=("oğuz",-5,"mami","mete")
print(first_tuple)
print(first_tuple[1:3])

print("-------DİCTİONARY--------")
print()
first_dictionary={"Name":"muhammed",
                  "Surname":"Agirman",
                  "age":23}
print(first_dictionary)
print(first_dictionary["Surname"])
print(first_dictionary.keys())
print(first_dictionary.values())

print("----------BOOLEAN--------")
print()
a=True
print(a)
print(type(a))
b=False
print(b)
print(type(b))
c=None
print(c)
print(type(c))