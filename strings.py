Python 3.13.9 (tags/v3.13.9:8183fa5, Oct 14 2025, 14:09:13) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#count
a="twinkle twinkle little star"
a.count("twinkle")
2
a.count("t")
5
a.count(" ")
3
a.count("i")
3
#find a string
a="code"
a.find("d")
2
a{2}
SyntaxError: invalid syntax
a[2]
'd'
b="codegnan"
b.find("n")
5
b[5]+b[7]
'nn'
c="hello"
c.find("l")
2
c[2:4]
'll'
c[2]+c[4]
'lo'
#escape sequences
#\n-> new line
#\t->tab space
a="name\nmobile\tmailid\ncity"
print(a)
name
mobile	mailid
city
b="name:Harika\nmobileno:8328011062\nmailid:harikapriyakurapati@gmail.com\tcity:vij"
print(b)
name:Harika
mobileno:8328011062
mailid:harikapriyakurapati@gmail.com	city:vij
#replace()
a="wait until you succeed"
a.replace("wait","work")
'work until you succeed'
b="wait wait until you succeed"
b.replace("wait","work")
'work work until you succeed'
b.replace("wait","work",1)
'work wait until you succeed'
#upper
#upper()
a="code"
a.upper()
'CODE'
#lowewr()
b="PYTHON"
b.lower()
'python'
c="harika"
c.capitalize()
'Harika'
d="python course"
d.title()
'Python Course'
e="i am in class"
e.capitalize()
'I am in class'
f="i am in class"
f.title()
'I Am In Class'
#truefalse()
a="python"
a.isupper()
False
a.islower()
True
a.isalpha()
True
b="python course"
b.isalpha()
False
b.isdigit()
False
c="5678"
c.isdigit()
True

e="codegnan"
e.startswith(c)
False
#alnum()
a="apple"
a.isalnum()
True
b="apple2"
b.isalnum()
True
#strip()
#lstrip(),rstrip()
a="    harika    "
a.strip()
'harika'
a.lstrip()
'harika    '
a.rstrip()
'    harika'

























































#split()
a="python java c c++"
a.split()
['python', 'java', 'c', 'c++']
b="I love music"
b.split()
['I', 'love', 'music']
c="pythonjavacc++"
c.cplit()
Traceback (most recent call last):
  File "<pyshell#95>", line 1, in <module>
    c.cplit()
AttributeError: 'str' object has no attribute 'cplit'. Did you mean: 'split'?
c.split()
['pythonjavacc++']
#join()
a="python","java","c","c++"
"".join(a)
'pythonjavacc++'
" ".join(a)
'python java c c++'
b="python" "java" "c" "c++"
"".join(b)
'pythonjavacc++'
" ".join(b)
'p y t h o n j a v a c c + +'
#concatenation
a="code"
b="gnan"
print(a+b)
codegnan
a="python"
b-"course"
Traceback (most recent call last):
  File "<pyshell#109>", line 1, in <module>
    b-"course"
TypeError: unsupported operand type(s) for -: 'str' and 'str'
b="course"
print(a+b)
pythoncourse
print(a+" "+b)
python course
fname="harika"
lname="k"
print(fname+lname)
harikak
print(fname+ " "+lname)
harika k
print(fname.title()+" "+lname.title())
Harika K
print((fname+" "+lname).title())
Harika K

#formatting
a=4
b=8
print(a+b)
12
print("the sum is",a66b)
Traceback (most recent call last):
  File "<pyshell#124>", line 1, in <module>
    print("the sum is",a66b)
NameError: name 'a66b' is not defined
print("the sum is",a+b)
the sum is 12
>>> x="harika"
>>> y="k"
>>> print("full name is",x+y)
full name is harikak
>>> print("full name is"," ",(x+y))
full name is   harikak
>>> print("full name is",(x+" "+y).title())
full name is Harika K
>>> city="vija"
>>> print(city)
vija
>>> print("city is",city)
city is vija
>>> 
>>> #format method
>>> a="motu"
>>> b="patlu"
>>> print("hello",a+b)
hello motupatlu
>>> print("hello {}{}".format(a,b))
hello motupatlu
>>> print("hello {} {}".format(a,b))
hello motu patlu
>>> print("hello {} hello{}".format(a,b))
hello motu hellopatlu
>>> print("hello {} hello {}".format(a,b).title())
Hello Motu Hello Patlu
>>> 
>>> #formatting string
>>> a="john"
>>> b="henry"
>>> print(f"hello {a}{b}")
hello johnhenry
>>> print(f"hello {a} {b})
...       
SyntaxError: unterminated f-string literal (detected at line 1)
>>> print(f"hello {a} {b}")
...       
hello john henry
>>> print(f"hello {a} hello {b}")
...       
hello john hello henry
>>> print(f"hello {a} hello {b}".title())
...       
Hello John Hello Henry
