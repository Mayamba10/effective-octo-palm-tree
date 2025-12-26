'''Here is a file attached. You have to perform the following operations of File Handling using Python -
Open a file in read mode.
print the content of the file.
Close the file after reading the content.
open the file in write mode.
add your name and age to the file.
close the file after writing the content.
open in append mode.
add your address to the file.
close the file after appending the content.'''

file_read = open('Codingal.txt', 'r')
print(file_read.read())
file_read.close()

file_write = open('Codingal.txt', 'w')
file_write.write('My name is Daniel and I am 10 years old.\n')
file_write.close()

file_append = open('Codingal.txt', 'a')
file_append.write('My address is No. 23, MA Muhammad Close, NAF Valley Estate, Asokoro, Abuja.\n')
file_append.close()



