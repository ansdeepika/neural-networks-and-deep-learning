
def train(d,w1,w2,b):
    l=[]
    k=1
    while True:
        print("epoch",k)
        k=k+1
        print("weights:",w1,w2)
        print("bias:",b)
        c=0
        for x,y in d.items():
            x1=x[0]
            x2=x[1]
            z=(w1*x1)+(w2*x2)+b
            if z>=0:
                y1=1
            else:
                y1=0
            e1=y-y1
            print("error is:",e1)
            if e1==0:
                c=c+1
            else:
                w1=w1+0.1*e1*x1
                w2=w2+0.1*e1*x2
                b=b+0.1*e1
        if c==len(d):
            l.append(w1)
            l.append(w2)
            l.append(b)
            break
    return l

def test(ans,x1,x2,y):
    w1=ans[0]
    w2=ans[1]
    b=ans[2]
    z=(w1*x1)+(w2*x2)+b
    if z>=0:
        y1=1
    else:
        y1=0
    print("Predicted output:",y1)
    if y1==y:
        print("Correctly trained")
    else:
        print("Wrongly trained")

d={(0,0):0,(0,1):0,(1,0):0,(1,1):1}
ans=train(d,0.2,0.3,-0.4)
print("Weights and bias:",ans)
test(ans,1,1,1)
