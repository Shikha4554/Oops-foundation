import pickle
list1=[10,20,30]
enc_data=pickle.dumps(list1)
print(enc_data,type(enc_data))
#write binary
with open('byte_file.py','wb') as f:
    f.write(enc_data)
#read binary
with open('byte_file.py','rb') as f:
    enc_data=f.read()
    bin_data=pickle.loads(enc_data)# convert bin data to python dict
    print(bin_data,type(bin_data))