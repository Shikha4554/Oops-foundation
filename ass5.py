class lower:
    @staticmethod
    def lowercase():
        res=''
        for i in range(ord('a'),ord('z')+1):
            res+=chr(i)
        return res
class Alpha(lower):
    @staticmethod
    def uppercase():
        res=''
        for i in range(ord('A'),ord('Z')+1):
            res+=chr(i)
        return res
class Characters(Alpha):
    @staticmethod
    def sp_ch():
        res=''
        for i in range(33,127):
            if not(chr(i).isalnum()):
                res+=chr(i)
        return res
ob1=Characters()
print(ob1.lowercase())
print(ob1.uppercase())
print(ob1.sp_ch())

