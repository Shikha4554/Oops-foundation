#File handeling with json file
#reading json file
import json
with open('student.json','r') as f:
    py_data=json.load(f)# convert json dato to python dict
    print(py_data)
    print(py_data['S001']['id'])
    print(py_data['S001']['name'])
#python dict allow duplicate key but json dos'nt
#"" allowed in json but '' is not, but in dict allow both
#with read method we get str not python dict that's why we use json.load

d1={
    "S003":{
    "id":"003",
    "name":"Yarun",
    "age":21,
    "email":"Y@gmail.com",
    "subject":"SQL",
    "city":"Mumbai"
    },
    "S004":{
    "id":"004",
    "name":"Neha",
    "age":21,
    "email":"N@gmail.com",
    "subject":"SQL",
    "city":"Mumbai"
    }
}
with open('demo.json','w') as f:
    py_data=json.dumps(d1)# convert json dato to python dict
    f.writelines(py_data)
