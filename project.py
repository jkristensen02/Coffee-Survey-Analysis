import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def main():
    data = pd.read_csv('coffee.csv')
    print(data.shape)



if __name__ == '__main__':
    main()