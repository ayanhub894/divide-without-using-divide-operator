def divide(a, b):
  sign = (-1 if ((a < 0) ^ (b < 0)) else 1); 
  a = abs(a); 
  b = abs(b);  
  q = 0 
  t = 0 
  for i in range(31, -1, -1):  
    if (t + (b << i) <= a): 
      t = t + b << i 
      q |= 1 << i 

  if sign == -1: 
    q = -q 
  return q 

a = int(input("Enter dividend: ")) 
b = int(input("Enter divisor: ")) 
print("Quotient is:", divide(a, b))
  

