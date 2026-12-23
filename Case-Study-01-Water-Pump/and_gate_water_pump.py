
x=[[0,0],[0,1],[1,0],[1,1]]
target=[0,0,0,1]
w1=0.2
w2=0.3
b=0.1
eta=0.5
epoch=0
while True:
    for i in range(4):
        net=x[i][0]*w1+x[i][1]*w2+b
        if net>=0:
            y=1
        else:
            y=0
        error=target[i]-y
        w1=w1+eta*error*x[i][0]
        w2=w2+eta*error*x[i][1]
        b=b+eta*error
    epoch+=1
    error_count=0
    for i in range(4):
        net=x[i][0]*w1+x[i][1]*w2+b
        if net>=0:
            y=1
        else:
            y=0
        if y!=target[i]:
            error_count+=1
    if error_count==0:
        break
print("Final Weights:",w1,w2)
print("Final Bias:",b)
print("Epochs:",epoch)
a=int(input("Enter overhead tank water level (0/1): "))
c=int(input("Enter underground tank water availability (0/1): "))
net=a*w1+c*w2+b
if net>=0:
    print("Water Pump ON")
else:
    print("Water Pump OFF")
