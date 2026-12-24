course = 'Python For Beginners' 
print(course)                           #PRINTS THE STRING
print(course.upper())                   #upper and lower are like built in functions 
print(course.lower())

print(course)                           #functions dont change the OG string when made any changes like using upper or lower

print(course.find('y'))                 #function to find the index of the character
print(course.find('Y'))
print(course.find('Python'))            #can also find the index of the whole word

print('Python' in course)               #python is there in course var or not
print('python' in course)

print(course.replace('For' , 4))        #replaces a word or character in the string
