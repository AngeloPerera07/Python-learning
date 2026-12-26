import numpy as np

array = np.array([[['A', 'B', 'C'],['D','E','F'],['G','H','I']],
                  [['J', 'K', 'L'],['M','O','P'],['Q','R','S']],
                  [['T', 'U', 'V'],['W','X','Y'],['Z','N','_']]])

#print(array.shape)  (3,3,3) --> depth (strati), righe, colonne

#print(array[1,1,1]) --> stampa 'O'

word = array[0,0,1] + array[0,2,2] + array[0,2,0]

print(word)