x = [10, 15, 20, 25, 30, 35, 40, 45, 50, 
            55, 60, 65, 70, 75, 80, 85, 90, 95, 
            100, 110]

# Sales (Y)
y = [25, 30, 40, 42, 50, 55, 65, 70, 78, 
         82, 90, 95, 100, 108, 115, 118, 125, 
         130, 138, 150]
         

def update_w_b(spendings,sales,w,b,alpha):
    dl_dw = 0.0
    dl_db = 0.0
    N = len(spendings)
    for i in range(N):
        dl_dw += -2*spendings[i]*(sales[i]-(w*spendings[i]+b))
        dl_db += -2*(sales[i]-(w*spendings[i]+b))
    w = w- (1 / float(N)) * dl_dw * alpha
    b = b -(1/float(N))*dl_db * alpha
    return w , b
    
def avg_loss(spendings,sales,w,b):
    N = len(spendings)
    total_error = 0.0
    for i in range(N):
        total_error += (sales[i]-(w*spendings[i]+b))**2
    return total_error / float(N)

def train(spendings,sales,w,b,alpha,epochs):
    for e in range(epochs):
        w , b = update_w_b(spendings,sales, w,b,alpha)
        if e % 300 == 0:
            print("epoch",e,"loss: ",avg_loss(spendings,sales,w,b))
    return w , b

def predict(x,w,b):
    return w*x + b
    
w,b = train(x,y,0.0,0.0,0.00001,15000)
x_new = 23.0
y_new = predict(x_new,w,b)
print(y_new)
