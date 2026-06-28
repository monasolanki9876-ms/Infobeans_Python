fn=input("Enter your first name:")
ln=input("Enter your last name:")
print("Full name:",fn+ln)

#Another type for this programm

fn,ln=input("Enter your first name and last name:").split()
print("Full name:",fn,ln)