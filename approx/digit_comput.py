from num.RationalNumber import *
import math
import matplotlib.pyplot as plt
import time


class BBP:

    def __init__(self, num_terms):
        '''
        This is class that contains all we need with the Bailey_Borwein_plouffe formula
        including the approximation method and the plotting method
        '''
    
        #approximation of Pi
        self.approx = RationalNumber()
        #number of terms to use for the approximation
        self.N = num_terms
        #storage to store approximations with number of terms up to self.N
        self.storage = []
        #storage to store the time it takes for the computer to compute appriximation with 
        #number of terms up to self.N and divisible by 1000 
        self.time_storage = []
        #storage to store errors corresponding to approximation with number of terms up 
        #to self.N and divisible by 1000
        self.error_storage = []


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

        t0 = time.time()
        for k in range(self.N+1):
            self.approx += RationalNumber(1, 16**k) * (
                RationalNumber(4, 8*k+1) - RationalNumber(2, 8*k+4) - RationalNumber(1, 8*k+5) - RationalNumber(1, 8*k+6)
                )
            if k % 1000 == 0:
                t1 = time.time()
                self.time_storage.append(t1 - t0)
                self.error_storage.append(abs(float(self.approx) - math.pi))
                print(f'pi approximation = {float(self.approx)} with number of terms {k+1}')
                print(f'computation for {k+1} terms took {t1 - t0} seconds')
            self.storage.append(float(self.approx))

        return self.approx, self.storage, self.error_storage, self.time_storage
    
    def plot(self):
        '''
        This function will plot the approximations with number of terms up to self.N
        
        Parameters:
        self.approx: the approximation returned by the function digit_compute_pi
        self.storage: the different approximations corresponding to terms up to self.N, also
        returned by the function digit_compute_pi
        '''

        range_x = [(x+1)*1000 for x in range(len(self.time_storage))]

        plt.figure(figsize=(12, 4))

        plt.subplot(1, 3, 1)
        plt.axhline(y=math.pi, color='red', linestyle='--', label='pi')
        plt.plot(range(len(self.storage)), self.storage, color='blue', label='approximation')
        plt.xlabel('number of terms')
        plt.ylabel('approximation value')

        plt.subplot(1, 3, 2)
        plt.plot(range_x, self.error_storage, color='red', label='error')
        plt.xlabel('number of terms')
        plt.ylabel('error value')

        plt.subplot(1, 3, 3)
        plt.plot(range_x, self.time_storage, color='red', label='error')
        plt.xlabel('number of terms')
        plt.ylabel('runtime')
        plt.show()