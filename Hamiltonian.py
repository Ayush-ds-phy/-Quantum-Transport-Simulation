
import numpy as np 
import matplotlib.pyplot as plt
n=25
H=np.zeros((n,n),dtype=np.float64)
for i in range (n):
    for j in range (n):
        if(i==j):
            H[i,j]=0
        elif(abs(i-j)==1):
            H[i,j]=1
print()
print("----Hamiltonian Matrix----")
for row in H:
    print(*row)

print()
eigenvalues, eigenvectors =np.linalg.eig(H)
X=[]
print(eigenvalues[0])
for i in eigenvalues:   
    plt.axvline(x=i, ymin=0, ymax=1, color='black')


plt.show()