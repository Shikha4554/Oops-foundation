#write mode
file=open('shu.txt','w')
file.write("hhghh hhghh hhihjhuihiuoiiu hjighygygygyhdsudsdwu")
data1="ghdgdg\n"
data2="jhsdhdnsn\n"
data3="kjdjdknk\n"
data4="jsdjsjkskj\n"
file.writelines([data1,data2,data3,data4])
file.close()

#read mode
file=open('shu.txt','r')
data=file.read()
data1=file.readline()
data2=file.readlines()
print(data)
print(data1)
print(data2)
file.close()

#append mode
file=open('shu.txt','a')
file.write("hhghh hhghh hhihjhuihiuoiiu hjighygygygyhdsudsdwu")
data1="ghdgdg\n"
data2="jhsdhdnsn\n"
data3="kjdjdknk\n"
data4="jsdjsjkskj\n"
file.writelines([data1,data2,data3,data4])
file.close()


#with keyword
with open('student.txt','a') as var:
    var.write("hhghh hhghh hhihjhuihiuoiiu hjighygygygyhdsudsdwu")
    data1="gh kjdfjd dgdg\n"
    data2="jhs sdjdj dhdnsn\n"
    var.writelines([data1,data2,data3,data4])
