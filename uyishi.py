# import json
# with open("user.json") as f:
#     data=json.load(f)
#     a=data["branches"]
#     for i in a:
#         print(i["name"])

#----------------------------------------------------

# with open("user.json") as f:
#     data=json.load(f)
#     a=data["branches"]
#     for i in range(len(a)):
#         for x in a[i]["students"]:
#             if x["course"]=="Python":
#                 print(x)

#---------------------------------------------------

# with open("user.json") as f:
#     data=json.load(f)
#     a=data["branches"]
#     for i in range(len(a)):
#         print(f"{a[i]["name"]} {len(a[i]["students"])}")

#-----------------------------------------------------

# with open("user.json") as f:
#     data=json.load(f)
#     a=data["branches"]
#     dct={}
#     for i in range(len(a)):
#         for x in a[i]["students"]:
#             if x["id"] not in dct:
#                 dct[x["id"]]={'name':x["name"],"payment":x["payment"],"branches":a[i]["name"]}
#             else:
#                 dct[x["id"]]["payment"]+=x["payment"]
#     print(f"{dct.get(max(dct,key=lambda x: dct[x]["payment"]))}")          

#----------------------------------------------------------

# with open("user.json") as f:
#     data=json.load(f)
#     a=data["branches"]
#     payment=0
#     for i in range(len(a)):
#         for x in a[i]["students"]:
#             payment+=x["payment"]
#     print(payment)        

#--------------------------------------------------------

# with open("user.json") as f:
#     data=json.load(f)
#     a=data["branches"]
#     for i in range(len(a)):
#         for x in a[i]["teachers"]:
#             if x["experience"]>=5:
#                 print(x)

#-------------------------------------------------------

# with open("user.json") as f:
#     data=json.load(f)
#     a = data['branches']
#     for i in range(len(a)):
#       flag = False
#     for x in a[i]['teachers']:
#         if x['subject'] != 'Python':
#             flag = True

#         if flag:
#             a[i] = a[i+1]
#     else:
#         print(a[i]['name'])