lst = [10,20,30]
tpl = (10,20,30)

lst[0] = 100
tpl[0] = 100  # this line will give us TypeError because tuple is immutable & cannot be modified after creation