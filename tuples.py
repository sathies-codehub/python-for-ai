empty = ()
print(empty)

co_ords = (1,2)
print(co_ords)
print(co_ords[0])
print(co_ords[1])

colors = ("red", "green", "blue")
print(colors)
print(colors[0])
print(colors[-1])
r,g,b = colors
print("R is "+str(r)+" G is "+str(g)+" B is "+str(b))

x,y = co_ords
print("X is "+str(x)+" Y is "+str(y))





print(colors)
del colors

print(colors) # NameError: name 'colors' is not defined