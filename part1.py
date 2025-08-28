#open file and read the contents
file = open('codingal.txt','r')
print(file.read())
(file.close())

#open file and read its first 8 characters
file = open('codingal.txt','r')
print("/nRead in parts /n")
print(file.read(8))
file.close()

#append your name and age in the file
file = open('codingal.txt','a')
file.write("Hi! I am a penguin and I am 1 years old.")
file.close()