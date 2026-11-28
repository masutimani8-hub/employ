import sys
name=sys.argv[1]
total=int(sys.argv[2])
days=int(sys.argv[3])
percentage=(days/total)*100
if percentage>75 :
   print("employee has attendance more than 75%")
else:
 print("employee has less than 75%")
