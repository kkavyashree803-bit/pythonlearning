#single line comment
print("hello world")
# mutli line comment
print("ONE")
'''
print("two")
'''
print("end")
filename="p1.py"
filesize="300kb"
fileindexnumber = 1001
print(filename,filesize,fileindexnumber)
print(type(filename),type(filesize),type(fileindexnumber))
v1=10
v2=1.0
v3=1.2+1j
v4=True
v5=""
print(type(v1),type(v2),type(v3),type(v4),type(v5))
#activity 2
s1="root:x:bin:bash"
print(s1[3])
print(s1[-1])
print(s1[-4:])
print(s1[:3])
s2="this is sample test report"
print(s2[5])
print(s2[8:14])
s4='hello'
print(s4.lower())
print(s4.upper())
s5="python "
print(s5.strip())
s6="programming:"
print(s6.strip(":"))
s7="\tdata\t"
print(s7.strip())
s8="\nsamplecode\n"
print(s8.strip())
s9=" a b c d e f g "
print(s9.count(""))
print('''
      filepartition: /dev/sdal
      partition size: 450gb
      file system type: xfs
      ''')
print('''
      =================================
      sshd PID:1234
      ---------------------------------
      cround PID:5612
      ---------------------------------
      nfsd PID:7823
      --------------------------------
      atd PID:9078
      ===============================
      ''')
b2="450"
b3="560"
sum=int(b2)+int(b3)
print(sum)
s15="14356.77"
float(s15)*0.12
n=100; m=456.67
str(n)
str(m)
print(type(n),type(m))
m=str(m)
n=str(n)
print(type(n),type(m))
a10=456
a9=int(a10)
a10=float(a10)
print(type(a9),type(a10))
s12="this is sample test"
s13="1.45"
s14=" "
print(len(s12))
print(len(s13))
print(len(s14))
print(len(s12)+len(s13)+len(s14))
p1=input("enter a disk partition name:")
s17=int(input("enter {} partition size:".format(p1)))
p2=input("enter a disk partition name:")
s18=int(input("enter {} partition size:".format(p2)))
total=s17+s18
print("partition name: {}\t size:{}".format(p1,s17))
print("partition name: {}\t size:{}".format(p2,s18))
print("-----------------------------------------")
print("\t total partition size:{}".format(total))
print("---------------------------------------")
n="root"
n2="Root"
print(n==n2)
counter=650
print(counter>1000)
lb=0.345
print(lb<0.045)
pno=int(input("enter a partition number:"))
print(pno >=1 and pno <=4)
dname=input("enter a disk name:")
print(dname=="scsi" or dname=="HDA")
