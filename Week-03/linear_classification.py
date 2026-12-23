x=[[0,0],[0,1],[1,0],[1,1]]
target=[0,0,1,1]
w1=0
w2=1
b=-0.5
lr=1

def activation(y):
    if y>=0:
        return 1
    else:
        return 0

epoch=0
while True:
    epoch+=1
    for i in range(len(x)):
        net=w1*x[i][0]+w2*x[i][1]+b
        y=activation(net)
        error=target[i]-y
        w1=w1+lr*error*x[i][0]
        w2=w2+lr*error*x[i][1]
        b=b+lr*error
    error_count=0
    for i in range(len(x)):
        net=w1*x[i][0]+w2*x[i][1]+b
        y=activation(net)
        if y!=target[i]:
            error_count+=1
    print("Epoch:",epoch,"Weights:",w1,w2,"Bias:",b)
    if error_count==0:
        break

def test(x1,x2):
    z=w1*x1+w2*x2+b
    y=activation(z)
    print("Input:",[x1,x2])
    print("Predicted Output:",y)

print("\nTesting:")
x1=int(input("Enter first input (0 or 1): "))
x2=int(input("Enter second input (0 or 1): "))
test(x1,x2)
