import sys
if len(sys.argv) == 1:
  c = float(sys.argv[1])
  f = (c * 9/5) + 32
  print("User input provided")
else:
  c =50  
  f = (c * 9/5) + 32
print("Fahrenheit =", f)
