classmates = ['aarav','shriya','sneha']
classmates[0]
classmates[-1]
classmates[1:3]
classmates.append("Dev")
print("append",classmates)
classmates.remove('aarav')
print("remove"),classmates
classmates.sort()
print("sorted",classmates)
classmates.reverse()
print("reversed",classmates)
teacher = {'name': 'sharama','id':12345,'email':'h@gmail.com','experience':8}
print(teacher['name'])
teacher['age']=34
print(teacher)
teacher['email']='sharama@gmail.com'
teacher.pop('age')
print(teacher)
print(teacher.get('experience','not found'))
roll_num = [1,2,3]
student = ['aarab','madav','emily']
classroom = dict(zip(roll_num,student))
print(classroom)
print(classroom[1])
