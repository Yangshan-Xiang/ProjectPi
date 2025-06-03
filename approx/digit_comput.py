from num.RationalNumber import *
import math
import matplotlib.pyplot as plt


class BBP:

    def __init__(self, num_terms):
        '''
        This is class that contains all we need with the Bailey_Borwein_plouffe formula
        including the approximation method and the plotting method
        '''
    
        #approximation of Pi
        self.approx = RationalNumber() 
        #real number of Pi, borrowed from math library and wrapped up as a RationalNumber instance
        self.pi = RationalNumber(math.pi*10**5, 10**5)
        #number of terms to use for the approximation
        self.N = num_terms 
        #error or distance between the approximation and math.pi
        self.E = RationalNumber() 
        #storage to store approximations with number of terms up to self.N
        self.storage = []


    def digit_compute_pi(self):
        '''
        This function will use the Bailey–Borwein–Plouffe formula to approximate pi

        Parameters:
        self.approx: the approximation which is initially RN()
        self.N: number of terms to approximate Pi with

        Outputs:
        self.approx: approximation of Pi with self.N terms
        self.E: the absolute difference of math.pi and self.approx
        '''

        for k in range(self.num_terms):
            self.approx += RationalNumber(1, 16**k) * (
                RationalNumber(4, 8*k+1) - RationalNumber(2, 8*k+4) - RationalNumber(1, 8*k+5) - RationalNumber(1, 8*k+6)
                )
            self.storage.append(self.approx)

        return self.approx, abs(self.approx - self.pi), self.storage
    
    def plot(self):
        '''
        This function will plot the approximations with number of terms up to self.N
        
        Parameters:
        self.approx: the approximation returned by the function digit_compute_pi
        self.storage: the different approximations corresponding to terms up to self.N, also
        returned by the function digit_compute_pi
        '''

        plt.figure(figsize=(8, 12))
        plt.axhline(y=self.pi, color='red', linestyle='--', label='pi')
        plt.plot(x=len(self.storage), y=self.storage, color='blue', label='approximation')
        plt.xlabel('number of terms')
        plt.ylabel('approximation value')
        plt.title('Plot of the BBP method showing convergence')
        plt.show()