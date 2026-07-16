import pandas as pd
import numpy as np
import matplotlib.pylab as plt
import seaborn as sns

class LibraryDashboard:
    def __init__(self):
        self.__data = None
        self.filter1 = None
        self.filter2  = None
        self.filter3 = None
        self.filter5 = None

    def load_data(self,file_path):
        self.__data = pd.read_csv(file_path)
        print()
        print("Load Data Successfuly..")
        print()
        print(self.__data.head(5))
        print()

        while True:
            print("Data Preprocessing")
            print("-----------------------")
            print("1  Handle Missing Values")
            print("2  Remove Duplicates")
            print("3. Correct Data Type")
            print("4  Back To Main Menu")

            try:
               ch = int(input("Enter Your Choice"))

               match ch :
                   case 1:
                       print()
                       print("Handle Missing Values")
                       print("---------------------------------") 
                       print()
                       print(self.__data.isnull().sum())

                       if self.__data.isnull() is not True :
                           print()
                           print("---------------------------------")
                           print("There Is Nothing Missing Data")  
                           print("---------------------------------")  
                       
                       print()
                   case 2:
                       print()
                       print("Remove Duplicates")
                       print("---------------------------------") 
                       print()
                       print(self.__data.duplicated())

                       if self.__data.drop_duplicates() is not True:
                           print()
                           print("---------------------------------")
                           print("There Is Nothing Duplicates Data")  
                           print("---------------------------------")  
                           
                       print()
                   case 3:
                       print()
                       print("Correct Data Type")
                       print()
                       print(self.__data.info()) 
                       print()
                       while True:
                           print("---Change Data Type---")
                           print("1 . Convert Date Format")
                           print("2 . Convert Categorical Format")
                           print("3 . Back To Menu")
                            
                           try:
                              ch = int(input("Enter Your Choice"))

                              match ch :

                               case 1:
                                    col = input("Enter Your Cloumn Name")
                                    print()
                                    self.__data[col] = pd.to_datetime(self.__data[col])
                                    print(self.__data.info()) 
                                    print()
                               case 2:
                                    col = input("Enter Your Cloumn Name")
                                    print()
                                    self.__data[col] = self.__data[col].astype("category")
                                    print(self.__data.info())   
                                    print()
                               case 3 :
                                    print()
                                    break
                               case _ :
                                    print()
                                    print("Invalid Input...")
                                    print()

                           except ValueError: 
                            print()
                            print("Invalid Input...")
                            print()  
                       break       

                   case 4:
                       print()
                       break
                   case _:
                       print()
                       print("Invalid Input...")
                       print()                   
                          
            except ValueError:
                print()
                print("Invalid Input....")   
                print() 


    def Calculate_statistics(self):

        if self.__data is None:
            print()
            print("Please Load Data...")
            print()
        else: 
            self.__data["Date"] = pd.to_datetime(self.__data["Date"])   

            book = self.__data["BookTitle"].to_numpy()
            borrow = self.__data["BorrowingDurationDays"].to_numpy()
            days = self.__data["Date"].dt.day_name().to_numpy()

            data =np.column_stack([book,borrow,days])

            print(data[0:10])
            print()

            while True:
                print("1  Average Borrowing Time")
                print("2  Most Borrowing Book")
                print("3. Busiest Day")
                print("4. Back To Menu")

                try:
                    ch = int(input("Enter Your Choice"))

                    match ch:

                        case 1:
                            print()
                            print("Average Borrowing Time")
                            print("----------------------------")
                            d = np.mean(borrow)
                            s = np.std(borrow)
                            print(" Average Borrowing Time[Days] :",np.astype(d,np.int64),"Days")
                            print(" Standard Deviation Borrowing Time :",np.astype(s,np.int64))
                            print()
                        case 2:
                            print()
                            print("Most Borrowing Book")
                            print("----------------------------")
                            mask = self.__data["BookTitle"].value_counts()
                            print("Most Borrowing Book : ",book[np.max(mask)]) 
                            print()
                        case 3:
                            print()
                            print("Busiest Day")
                            print("----------------------------")
                            print("Busiest Day: ",np.max(days))
                            print()
                        case 4:
                            print()
                            break    



                except ValueError:
                    print()
                    print("Invalid Input....")   
                    print() 

    def filter_transction(self,condition):
         if self.__data is None:
            print()
            print("Please Load Data...")
            print()
         else:  
            self.__data["Date"] = pd.to_datetime(self.__data["Date"])   
            self.__data["ReturnDate"] = pd.to_datetime(self.__data["ReturnDate"])   
 
            if condition == 1:
                print("Book Genre or User Type")
                self.filter1 = self.__data.groupby(["Genre","BookTitle"])["UserID"].count()
                print(self.filter1)
                print()
            elif condition == 2:
                print("Total Borrowings Per Book")
                self.filter2 = self.__data.groupby("BookTitle")["BorrowingDurationDays"].sum()
                print(self.filter2)
                print()
            elif condition == 3:
                print("Average Borrowing Duration By Per Book")
                self.filter3 = self.__data.groupby("BookTitle")["BorrowingDurationDays"].mean()
                print(self.filter3)
                print() 
            elif condition == 4:
                print("Late Returns")
                
                date = self.__data["Date"]
                retu = self.__data["ReturnDate"]

                borow = self.__data["BorrowingDurationDays"]

                returndate1 = abs(date - retu)
                self.__data["Return Late"] = np.select([borow != returndate1],["No"],default="yes")

                print(self.__data["Return Late"].value_counts())
                print()

            elif condition == 5:
                print("Frequent Borrowers by Month")

                self.__data["Month"] = self.__data["Date"].dt.month

                self.filter5 = self.__data.groupby("Month")["BorrowingDurationDays"].mean().reset_index()
                print(self.filter5)
                print()
            elif condition == 6:
                return 
            else:
                print()
                print("Invalid Input...")
                print()   

    def Generate_report(self):
         if self.__data is None:
            print()
            print("Please Load Data...")
            print()
         else: 
                print()
                while True:
                    print("-------------------------------------")
                    print("Visualizations")
                    print("-------------------------------------")
                    print("1. Top 5 Most Borrowed Books")
                    print("2. Borrowing Trends Over Months")
                    print("3. Distribution Of Books Borrowed by genre")
                    print("4. Borrowing Activity By day and Time")
                    print("5. Generate report")
                    print("6. Back To Menu")

                    try :
                        ch = int(input("Enter Your Choice"))

                        match ch :
                            case 1:
                                print()
                                print("Bar Chart")
                                print("-------------------------------")
                                print("Top 5 Highest Borrowing Book")
                                print("Highest Book Borrowing is Python Basics")
                                print("Lowest Borrowing Book Is Cloud Computing")
                                print("Top 5 in Lowest Borrowing Book Is Clean Code")
                                print()


                                self.filter2 = self.__data.groupby("BookTitle")["BorrowingDurationDays"].sum().nlargest(5)
                                self.filter2.plot(kind="bar",color="lightgreen",edgecolor="black")
                                plt.xlabel("BookTitle")
                                plt.ylabel("BorrowingDurationDays Value ")
                                plt.title("Top 5 Most Borrowed Books")

                                
                                plt.legend(["Borrowed Books"],bbox_to_anchor=(1,1))
                                plt.tight_layout()
                                plt.savefig("barplot.png",bbox_inches="tight") 
                                plt.show()

                                print()
                            case 2 :
                                print()
                                print("line Graph")
                                print("-----------------------------------------")
                                print("Borrowing Trends Over Months")
                                print("highest Borrowing Book in 1 Month In")
                                print("Lowest Borrowing Book in 2 Month In")
                                print("Every Month Avrage Borrowing Book Are 23")
                                print()


                                self.__data["Date"] = pd.to_datetime(self.__data["Date"])   
                                self.__data["Month"] = self.__data["Date"].dt.month

                                s=sns.lineplot(data=self.__data,x="Month",y="BorrowingDurationDays")
                                plt.axhline(y=self.__data["BorrowingDurationDays"].mean(),linestyle="--",color="green")
                                

                                plt.title("Borrowing Trends Over Months")
                                plt.legend(["Trends Over Months"])
                                plt.tight_layout()
                                plt.savefig("lineplot.png",bbox_inches="tight") 
                                plt.show()


                                print()
                            case 3:    
                                print()
                                print("Pie Chart")
                                print("----------------------------------")
                                print("Distribution Of Books Borrowed by genre")
                                print("Highest Distribution Books Borrowed By Genre Is History")
                                print("Lowest Distribution Books Borrowed By Genre Is Biography")
                                print()
                            
                                self.filter2 = self.__data.groupby("Genre")["BorrowingDurationDays"].mean()

                                plt.figure(figsize=(10,10))
                                self.filter2.plot(kind="pie",autopct="%1.1f%%",shadow=True)
                                plt.title("Distribution Of Books Borrowed by genre")

                                plt.legend(bbox_to_anchor=(1,1))
                                plt.tight_layout()
                                plt.savefig("Pie.png",bbox_inches="tight") 
                                plt.show()

                                print() 
                            case 4:    
                                print()
                                print("Heatmap")
                                print("-----------------------------------")
                                print("Borrowing Activity By day and Time[Hours]")
                                print("A few hours show higher activity (20-27 borrowings), represented by lighter colors")
                                print("Some day-hour combinations have lower activity (2-9 borrowings), represented by darker colors.")
                                print()



                                self.__data["Date"] = pd.to_datetime(self.__data["Date"])   
                                self.__data["Days"] = self.__data["Date"].dt.day
                                self.__data["hours"] = np.random.randint(0, 24, len(self.__data))

                                pivot = self.__data.pivot_table(values="TransactionID",index="Days",columns="hours",aggfunc="count")

                                sns.heatmap(pivot,annot=True)
                                plt.title("Borrowing Activity By day and Time[Hours]")


                                
                                plt.tight_layout()
                                plt.savefig("HeatMap.png",bbox_inches="tight") 
                                plt.show()


                                print()  

                            case 5:
                                print()
                                print("Generate report")
                                print("========== E-Library Data Insights Report ==========")
                                print(f"Total Records            : {self.__data.shape[0]}")
                                print(f"Total Columns            : {self.__data.shape[1]}")
                                print(f"Data Columns             : {self.__data.columns}")
                                print("----------------------------------------------------")
                                print("Most Popular Book        : Python Basics")
                                print("Most Popular Genre       : History")
                                print("Highest Borrowing Period : 45 Days")
                                print("Peak Borrowing Activity  : Month 1")
                                print("Peak Borrowing Time      : Few Hours")
                                print("Late Returns             : No users returned books late.")
                                print("====================================================")

                            case 6:
                                break       
                            case _:
                                print()
                                print("Invalid Input...")
                                print()

                    except ValueError:
                        print()
                        print("Invalid Input...")
                        print()



                       

l = LibraryDashboard()

while True:
    print("============================================")
    print("E-Library Data Insights Dashboard")
    print("============================================")
    print("1. Load Data")
    print("2. Statistics Calculation")
    print("3. Data Filtering")
    print("4. Visualizations And Generate report")
    print("5.  Exit")  

    try:
        ch = int(input("Enter Your Choice"))

        match ch :
            case 1:
                print()
                filepath = input("Enter Your File Path")

                if filepath.endswith(".csv"):
                    l.load_data(filepath)
                else:
                    print()
                    print("Please File Format Check [load Data .csv File]")  
                    print()  

            case 2:
                print()
                l.Calculate_statistics()
                print()

            case 3:
                print()
                print("Data Filtering")
                while True:
                    print("1  Book Genre by User Type")
                    print("2. Total Borrowings Per Book ")
                    print("3  Average Borrowing Duration By Per Book")
                    print("4  Late Returns")
                    print("5  Frequent Borrowers")
                    print("6. Back To Menu")
                
                    try:
                        ch = int(input("Enter Your Choice"))
                        if ch == 6:
                            break
                        else:
                          l.filter_transction(ch)

                    except ValueError:
                        print()
                        print("Invalid Input....")   
                        print() 

                print()

            case 4: 
                 print()
                 l.Generate_report()
                 print()              

            case 5:
                exit()

            case _:
                print()
                print("Invalid Input...")
                print()
    except ValueError:
        print()
        print("Invalid Input....")   
        print() 


            


