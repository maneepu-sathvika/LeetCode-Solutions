class Solution(object):
    def fib(self, n):
       if n==0:  #checking if the input is zero 
            return 0
       if n==1:
            return 1  #checked the input is 1 and return is also 1
       #initalizing the variables 
       a=0 
       b=1
       # looping 
       for i in range(2,n+1):  # generating indices from 2 upto n 
           c=a+b
           a=b
           b=c
       
       return b
        