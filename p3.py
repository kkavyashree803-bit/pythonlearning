#python comments
#------
print("ONE")
print("TWO")
#print ("THREE") <===single line comment
print("FOUR")

#numbers -imt,float,complex
Fname="/var/log/repo.log"
count=56
f=1.34
print(Fname,type(Fname))
print(count,type(count))
print(f,type(f))
a=10
b=20
c=45
d=343.56
print(a,b,c,d)
print(type(a))
print(type(d))
print(10+20)
print(10-4)
print(10*5)
print(10/5)
print(10%4)
print(2**3)
print(2**5)
print(3**4)
print(45//5)
v=10+5j
print(v,type(v))

#string
print(type("sd@+ "))
print(type(""))
a="welcome"
print(a[0])
print(a[-1])
a="welcome to python"
print(len(a))
print(a[0])
print(a[5:9])
print(a[5:])
print(a[:5])
a="python"
b="programming"
print(a+b)
print("a"+str(5))
print(str(10)+str(20))
print("-"*50)
s="welcome"
print(s.upper())
print(s.lower())
b='''
unix
linux
winx
sunos
'''
print(b)
eid=1345
ecost=23232.45
ename="kavya"
print("emp id is:",eid)
print("emp cost is:",ecost)
print("emp name is:",ename)
print("emp id is:%d"%(eid),"emp cost is:%f"%(ecost),"emp name is:%s"%(ename))
print(ord("a"))
print(chr(97))
c="abc"
for var in c:
    print(var)
    print(ord(var))
a1=10
b1=20
print(float(a1))
print(str(b1))
print("msg1")
print("msg2")
name2=input("enter your name")
print("hello..{}".format(name2))
print(3.456>3.3)
print(5>=5)
print("root" !="Root")
user = "root"
print(user != "Root")
name10 = input("enter your name")
print(len(name10) == 0)
port =567
print(port>500 and port <600)
var="bash"
print(var=="ksh" or var=="bash")
print("e" in "hii")
print("e" not in "hii")



