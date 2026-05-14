Python 3.11.1 (tags/v3.11.1:a7a450f, Dec  6 2022, 19:58:39) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
a=2
b=4
a&b
0
a=5
b=7
a&b
5
bin(2)
'0b10'
bin(4)
'0b100'
>>> bin(5)
'0b101'
>>> bin(7)
'0b111'
>>> a=3
>>> b=6
>>> a&b
2
>>> bin(3)
'0b11'
>>> bin(6)
'0b110'
>>> 
>>> #or
>>> a=4
>>> b=6
>>> a|b
6
>>> #not
>>> a=6
>>> ~6
-7
>>> #XOR
>>> a=6
>>> b=8
>>> a^b
14
>>> #leftshift
>>> a=6
>>> a<<3
48
>>> #rightshift
>>> a=6
>>> a>>3
0
>>> a=8
>>> a>>3
1
