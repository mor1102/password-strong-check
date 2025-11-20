#בודקת את אורך הסיסמה
def LengthOfPassword(string):
    points=0
    if len(string)>=8 and len(string)<=11:
        point+=1
    if len(string)>12:
        points+=2
    return points

#בודקת אם יש תווים מורכבים
def murkavot(string):
    points=0
    little=False
    big=False
    numbers=False
    special=False
    for i in range(len(string)):
        if  little==False and (string[i]>='a' and string[i]<='z'):
            points+=1
            little=True
        elif big==False and (string[i]>='A'and string[i]<='Z'):
            points+=1
            big=True
        elif numbers==False and '0' <= string[i] <= '9':
            points+=1
            numbers=True
        elif special==False and not string[i].isalnum():
            points+=1
            special=True
    return points

#בודקת אם יש מיליםנפוצות
def commonWords(string):
    points=0
    if "admin" in string or "123456" in string:
        points-=2
    return points

password="adminD@12345aaaa"
total_points=LengthOfPassword(password)+murkavot(password)+commonWords(password)
def FinalGrade(total_points):
    if total_points<=0:
        print("weak password")
    if 1<=total_points<=3:
        print("average password")
    else:
        print ("strong password")
FinalGrade(total_points)
        