course = 'Python For Beginners'
print(course)                           #PRINTS THE STRING
print(course.upper())                   #upper and lower are like built in functions 
print(course.lower())

print(course)                           #functions dont change the OG string when made any changes like using upper or lower

print(course.find('y'))                 #function to find the index of the character
print(course.find('Y'))
print(course.find('Python'))                 #can also find the index of the whole word

print('Python' in course)               #python is there in course var or not
print('python' in course)

print(course.replace('For' ,'4'))       #replaces a word or character in the string

print(len(course))                      #returns the length of the string

print(course[0])                        #returns the character of string of index a {var[a]} -P
print(course[-1])                       #returns the character of the string from behind- s
print(course[0:3])                      #returns the characters having indices 0 to 3- Pyt (3 not included)

first = "Unnati"
last = "Solanki"
full = first + " " + last               #concat 
Full = f"{first} {last}"                #concat
print(full)
print(Full)

print(course.title())                   #capalises all the first letters of alll the words in the string 
print(course.strip())                   #removes the blank space from beginning and ending
print(course.rstrip())                  #removes the black space form right side (end)
print(course.lstrip())
