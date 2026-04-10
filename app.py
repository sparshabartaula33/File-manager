import os

def create_file(filename):
    try: 

        with open(filename, "x") as file:
         file.write(f"File Name {filename} : Created Successfully ")

    except FileExistsError:
      print(f"File Name{filename} already exists")   
    except Exception as E:
       print("An error occured")

def view_all_files():
   files = os.listdir()
   if not files:
      print("No file found")
   else :
      print("Files in directory")
      for file in files :
         print(file)

def delete_file(filename):
   try:
      os.remove(filename)
      print(f"{filename} has been deleted! ")
   except FileNotFoundError:
      print("file not found")
   except Exception as E:
      print("An error occured")

def read_file(filename):
   try:
      with open(filename,"r") as f:
         content = f.read()
         print(f"content of '{filename}' :\n{content} ")
   except FileNotFoundError:
      print("File name doesnt exist")
   except Exception as E :
      print("An error occured")

def edit_file(filename):
   try:
      with open(filename,"a") as f:
         content = input("Enter data to add:")
         f.write(content + "\n")
         print("Content added to filename")
   except FileNotFoundError:
      print("File name doesnt exist")
   except Exception as E :
      print("An error occured")
      
def main():
   while True:
      print("FILE MANAGEMENT APP")
      print("1 : Create a file")
      print("2 : View all file")
      print("3 : Delete a file")
      print("4 : Read a file")
      print("5 : Edit a file")
      print("6 : Exit")


      choice = input("Enter yout choice(1-6) : ")

      if choice =='1':
         filename = input("Enter the filename to create : ")
         create_file(filename)
      elif choice =='2':
         view_all_files()
      elif choice =='3':
         filename = input("enter file name you want to delete")
         delete_file(filename)
      elif choice =='4':
         filename = input("Enter file name to print")
         read_file(filename)
      elif choice =='5':
         filename = input("Enter file name to edit")
         edit_file(filename)
      elif choice =='6':
         print("Closing the app")
         break
      else:
         print("Invalid syntax")
if __name__ == "__main__":
   main()
   print("\n")


         
    

      



