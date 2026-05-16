from tkinter import*
from tkinter import ttk
import random
import time
import datetime
from tkinter import messagebox
import mysql.connector

class Hospital:
    def __init__(self,root):
        self.root=root
        self.root.title("Hospital Management System")
        self.root.geometry("1540x800+0+0")
        
        self.Nameoftablets = StringVar()
        self.ref = StringVar()
        self.Dose = StringVar()
        self.NumberofTablets = StringVar()
        self.Lot = StringVar()
        self.Issuedate = StringVar()
        self.Expdate = StringVar()
        self.DailyDose = StringVar()
        self.sideEffect = StringVar()
        self.FurtherInformation = StringVar()
        self.StorageAdvice = StringVar()
        self.DrivingUsingMachine = StringVar()
        self.HowToUseMedication = StringVar()
        self.PatientId = StringVar()
        self.nhsNumber = StringVar()
        self.PatientName = StringVar()
        self.DateOfBirth = StringVar()
        self.PatientAddress = StringVar()
        self.BloodPressure = StringVar()
        self.Medication = StringVar()
        
        
        lbltitle=Label(self.root,bd=20,relief=RIDGE,text="HOSPITAL MANAGEMENT SYSTEM",fg="red",bg="white",font=("times new roman",50,"bold"))
        lbltitle.pack(side=TOP,fill=X)
        
        # =================== Dataframe====================
        Dataframe=Frame(self.root,bd=20,padx=20,relief=RIDGE)
        Dataframe.place(x=0, y=130, width=1530, height=400)
        
        DataframeLeft=LabelFrame(Dataframe,bd=10,padx=20,relief=RIDGE,
                                                  font=("times new roman",12,"bold"),text="Patient Information")
        DataframeLeft.place(x=0, y=5, width=980, height=350)
        
        DataframeRight=LabelFrame(Dataframe,bd=10,relief=RIDGE,padx=10,
                                                  font=("times new roman",12,"bold"),text="Prescription")
        DataframeRight.place(x=990, y=5, width=460, height=350)
        
        
        # ====================== buttons frame ================================
        Buttonframe=Frame(self.root,bd=20,relief=RIDGE)
        Buttonframe.place(x=0,y=530,width=1530,height=70)
        
        
        # ====================== Details frame ================================
        Detailsframe=Frame(self.root,bd=20,relief=RIDGE)
        Detailsframe.place(x=0,y=600,width=1530,height=190)
        
        # =================== DataframeLeft==========================
        lblNameTablet=Label(DataframeLeft,text="Names of Tablet",font=("arial",12,"bold"),padx=2,pady=6)
        lblNameTablet.grid(row=0,column=0,sticky=W)
        
        comNameTablet=ttk.Combobox(DataframeLeft,textvariable=self.Nameoftablets,state="readonly",font=("arial",12,"bold"),width=33)
        comNameTablet["values"]=("Nice","Corona Vacacine","Acetaminophen","Adderall","Amlodipine","Ativan")
        comNameTablet.current(0)
        comNameTablet.grid(row=0,column=1)
        
        lblref=Label(DataframeLeft,font=("arial",12,"bold"),text="Refence No:",padx=2)
        lblref.grid(row=1,column=0,sticky=W)
        txtref=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.ref,width=35)
        txtref.grid(row=1,column=1)
        
        lblDose=Label(DataframeLeft,font=("arial",12,"bold"),text="Dose:",padx=2,pady=4)
        lblDose.grid(row=2,column=0,sticky=W)
        txtDose=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.Dose,width=35)
        txtDose.grid(row=2,column=1)
        
        lblNoOftablets=Label(DataframeLeft,font=("arial",12,"bold"),text="No of Tablets:",padx=2,pady=6)
        lblNoOftablets.grid(row=3,column=0,sticky=W)
        txtNoOftablets=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.NumberofTablets,width=35)
        txtNoOftablets.grid(row=3,column=1)
        
        lblLot=Label(DataframeLeft,font=("arial",12,"bold"),text="Lot:",padx=2,pady=6)
        lblLot.grid(row=4,column=0,sticky=W)
        txtLot=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.Lot,width=35)
        txtLot.grid(row=4,column=1)
        
        lblissueDate=Label(DataframeLeft,font=("arial",12,"bold"),text="Issue Date:",padx=2,pady=6)
        lblissueDate.grid(row=5,column=0,sticky=W)
        txtissueDate=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.Issuedate,width=35)
        txtissueDate.grid(row=5,column=1)
        
        lblExpDate=Label(DataframeLeft,font=("arial",12,"bold"),text="Exp Date:",padx=2,pady=6)
        lblExpDate.grid(row=6,column=0,sticky=W)
        txtExpDate=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.Expdate,width=35)
        txtExpDate.grid(row=6,column=1)
        
        lblDailyDose=Label(DataframeLeft,font=("arial",12,"bold"),text="Daily Dose:",padx=2,pady=6)
        lblDailyDose.grid(row=7,column=0,sticky=W)
        txtDailyDose=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.DailyDose,width=35)
        txtDailyDose.grid(row=7,column=1)
        
        lblSideEffect=Label(DataframeLeft,font=("arial",12,"bold"),text="Side Effect:",padx=2,pady=6)
        lblSideEffect.grid(row=8,column=0,sticky=W)
        txtSideEffect=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.sideEffect,width=35)
        txtSideEffect.grid(row=8,column=1)
        
        lblFurtherinfo=Label(DataframeLeft,font=("arial",12,"bold"),text="Further Information:",padx=2,pady=6)
        lblFurtherinfo.grid(row=0,column=2,sticky=W)
        txtFurtherinfo=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.FurtherInformation,width=35)
        txtFurtherinfo.grid(row=0,column=3)
        
        lblBloodPressure=Label(DataframeLeft,font=("arial",12,"bold"),text="Blood Pressure:",padx=2,pady=6)
        lblBloodPressure.grid(row=1,column=2,sticky=W)
        txtBloodPressure=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.BloodPressure,width=35)
        txtBloodPressure.grid(row=1,column=3)
        
        lblStorage=Label(DataframeLeft,font=("arial",12,"bold"),text="Storage Advice:",padx=2,pady=6)
        lblStorage.grid(row=2,column=2,sticky=W)
        txtStorage=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.StorageAdvice,width=35)
        txtStorage.grid(row=2,column=3)
        
        lblMedicine=Label(DataframeLeft,font=("arial",12,"bold"),text="Medication:",padx=2,pady=6)
        lblMedicine.grid(row=3,column=2,sticky=W)
        txtMedicine=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.Medication,width=35)
        txtMedicine.grid(row=3,column=3,sticky=W)
        
        lblPatientId=Label(DataframeLeft,font=("arial",12,"bold"),text="Patient Id:",padx=2,pady=6)
        lblPatientId.grid(row=4,column=2,sticky=W)
        txtPatientId=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.PatientId,width=35)
        txtPatientId.grid(row=4,column=3)
        
        lblNhsNumber=Label(DataframeLeft,font=("arial",12,"bold"),text="NHS Number:",padx=2,pady=6)
        lblNhsNumber.grid(row=5,column=2,sticky=W)
        txtNhsNumber=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.nhsNumber,width=35)
        txtNhsNumber.grid(row=5,column=3)
        
        lblPatientname=Label(DataframeLeft,font=("arial",12,"bold"),text="Patient Name:",padx=2,pady=6)
        lblPatientname.grid(row=6,column=2,sticky=W)
        txtPatientname=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.PatientName,width=35)
        txtPatientname.grid(row=6,column=3)
        
        lblDateOfBirth=Label(DataframeLeft,font=("arial",12,"bold"),text="Date Of Birth:",padx=2,pady=6)
        lblDateOfBirth.grid(row=7,column=2,sticky=W)
        txtDateOfBirth=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.DateOfBirth,width=35)
        txtDateOfBirth.grid(row=7,column=3)
            
        lblPatientAddress=Label(DataframeLeft,font=("arial",12,"bold"),text="Patient Address:",padx=2,pady=6)
        lblPatientAddress.grid(row=8,column=2,sticky=W)
        txtPatientAddress=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.PatientAddress,width=35)
        txtPatientAddress.grid(row=8,column=3)
        
        # ======================== DataframeRight ==========================
        self.txtPrescription=Text(DataframeRight,font=("arial",12,"bold"),width=45,height=16,padx=2,pady=6)
        self.txtPrescription.grid(row=0,column=0)
        
        # ======================== Buttons ==========================
        btnPrescription=Button(Buttonframe,text="prescription",bg="light green",fg="white",font=("arial",12,"bold"),width=23,height=1,command=self.prescription,padx=2,pady=6)
        btnPrescription.grid(row=0,column=0,padx=3,pady=5)
        btnPrescriptionData=Button(
            Buttonframe,
            text="prescription Data",
            bg="pink",
            fg="white",
            font=("arial",12,"bold"),
            width=20,
            height=1,
            command=self.iprescriptionData,
            padx=2,
            pady=6
        )
        btnPrescriptionData.grid(row=0,column=1,padx=3,pady=5)
        btnUpdate=Button(Buttonframe,text="Update",bg="orange",fg="white",font=("arial",12,"bold"),width=20,height=1, command=self.update_data,padx=2,pady=6)
        btnUpdate.grid(row=0,column=2,padx=3,pady=5)
        btnDelete=Button(Buttonframe,text="Delete",bg="red",fg="white",font=("arial",12,"bold"),width=20,height=1,command=self.delete,padx=2,pady=6)
        btnDelete.grid(row=0,column=3,padx=3,pady=5)
        btnClear=Button(Buttonframe,text="Clear",bg="purple",fg="white",font=("arial",12,"bold"),width=20,height=1,command=self.clear,padx=2,pady=6)
        btnClear.grid(row=0,column=4,padx=3,pady=5)
        btnExit=Button(Buttonframe,text="Exit",bg="black",fg="white",font=("arial",12,"bold"),width=20,height=1,command=self.iExit,padx=2,pady=6)
        btnExit.grid(row=0,column=5,padx=3,pady=5)
        
        # ======================== Table =======================================
        # ======================== Scrollbar =====================================
        scroll_x=ttk.Scrollbar(Detailsframe,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(Detailsframe,orient=VERTICAL)
        self.hospital_table = ttk.Treeview(
    Detailsframe,
    columns=("nameoftable","ref","dose","nooftablets","lot",
            "issuedate","expdate","dailydose","bloodpressure","storage",
            "NHSNumber","pname","dob","address"),
    xscrollcommand=scroll_x.set,
    yscrollcommand=scroll_y.set
)
        
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        
        scroll_x.config(command=self.hospital_table.xview)
        scroll_y.config(command=self.hospital_table.yview)
        
        self.hospital_table.heading("nameoftable",text="Name Of Tablets")
        self.hospital_table.heading("ref",text="Reference No.")
        self.hospital_table.heading("dose",text="Dose")
        self.hospital_table.heading("nooftablets",text="No Of Tablets")
        self.hospital_table.heading("lot",text="Lot")
        self.hospital_table.heading("issuedate",text="Issue Date")
        self.hospital_table.heading("expdate",text="Exp Date")
        self.hospital_table.heading("dailydose",text="Daily Dose")
        self.hospital_table.heading("bloodpressure",text="Blood Pressure")
        self.hospital_table.heading("storage",text="Storage")
        self.hospital_table.heading("NHSNumber",text="NHS Number")
        self.hospital_table.heading("pname",text="Patient Name")
        self.hospital_table.heading("dob",text="DOB")
        self.hospital_table.heading("address",text="Address")
        
        self.hospital_table["show"]="headings"
        
        self.hospital_table.pack(fill=BOTH,expand=1)
        self.hospital_table.column("nameoftable",width=100)
        self.hospital_table.column("ref",width=100)
        self.hospital_table.column("dose",width=100)
        self.hospital_table.column("nooftablets",width=100)
        self.hospital_table.column("lot",width=100)
        self.hospital_table.column("issuedate",width=100)
        self.hospital_table.column("expdate",width=100)
        self.hospital_table.column("dailydose",width=100)
        self.hospital_table.column("bloodpressure",width=100)
        self.hospital_table.column("storage",width=100)
        self.hospital_table.column("NHSNumber",width=100)
        self.hospital_table.column("pname",width=100)
        self.hospital_table.column("dob",width=100)
        self.hospital_table.column("address",width=100)
        
        self.hospital_table.pack(fill=BOTH,expand=1)
        self.hospital_table.bind("<ButtonRelease-1>",self.get_cursor)
        
        
        
        self.fatch_data()
        
    # ===================== Functionality Declaration ======================

    def iprescriptionData(self):
        if self.ref.get() == "":
            messagebox.showerror("Error", "All Fields are required")

        else:
            conn = mysql.connector.connect(
                host="localhost",
                username="root",
                password="Test@123",
                database="Mydata"
            )

            my_cursor = conn.cursor()

            my_cursor.execute(
                "INSERT INTO hospital VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                (
                    self.Nameoftablets.get(),
                    self.ref.get(),
                    self.Dose.get(),
                    self.NumberofTablets.get(),
                    self.Lot.get(),
                    self.Issuedate.get(),
                    self.Expdate.get(),
                    self.DailyDose.get(),
                    self.BloodPressure.get(),
                    self.StorageAdvice.get(),
                    self.nhsNumber.get(),
                    self.PatientName.get(),
                    self.DateOfBirth.get(),
                    self.PatientAddress.get()
                )
            )

            conn.commit()
            self.fatch_data()
            conn.close()

            messagebox.showinfo("Success", "Database Connected")
            
    def update(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="Test@123",database="Mydata")
        my_cursor=conn.cursor()
        my_cursor.execute("update hospital set NameofTablets=%s,Dose=%s,No_Of_Tablets=%s,Lot=%s,Issue_Date=%s,Exp_Date=%s,Daily_Date=%s,Storage_Advice=%s,NhsNumber=%s,Patient_Name=%s,DOB=%s,Address=%s where Reference_No=%s",(
             self.Nameoftablets.get(),
                    self.ref.get(),
                    self.Dose.get(),
                    self.NumberofTablets.get(),
                    self.Lot.get(),
                    self.Issuedate.get(),
                    self.Expdate.get(),
                    self.DailyDose.get(),
                    self.BloodPressure.get(),
                    self.StorageAdvice.get(),
                    self.nhsNumber.get(),
                    self.PatientName.get(),
                    self.DateOfBirth.get(),
                    self.PatientAddress.get()
            
        ))
    
    def fatch_data(self):
         conn=mysql.connector.connect(host="localhost",username="root",password="Test@123",database="Mydata")
         my_cursor=conn.cursor()
         my_cursor.execute("select * from hospital")
         rows=my_cursor.fetchall()
         if len(rows)!=0:
             self.hospital_table.delete(*self.hospital_table.get_children())
             for i in rows:
                 self.hospital_table.insert("",END,values=i)
                 
                 conn.close()
    def get_cursor(self,event=""):
        cursor_row=self.hospital_table.focus()
        content=self.hospital_table.item(cursor_row)
        row=content["values"]
        self.Nameoftablets.set(row[0])
        self.ref.set(row[1])
        self.Dose.set(row[2])
        self.NumberofTablets.set(row[3])
        self.Lot.set(row[4])
        self.Issuedate.set(row[5])
        self.Expdate.set(row[6])
        self.DailyDose.set(row[7])
        self.BloodPressure.set(row[8])
        self.StorageAdvice.set(row[9])
        self.nhsNumber.set(row[10])
        self.PatientName.set(row[11])
        self.DateOfBirth.set(row[12])
        self.PatientAddress.set(row[13])
           

                
            
    # ================= Prescription =================
    def prescription(self):
        self.txtPrescription.insert(END, "Name Of Tablet:\t\t" + self.Nameoftablets.get() + "\n")
        self.txtPrescription.insert(END, "Reference No:\t\t" + self.ref.get() + "\n")
        self.txtPrescription.insert(END, "Dose:\t\t" + self.Dose.get() + "\n")
        self.txtPrescription.insert(END, "No Of Tablets:\t\t" + self.NumberofTablets.get() + "\n")
        self.txtPrescription.insert(END, "Lot:\t\t" + self.Lot.get() + "\n")
        self.txtPrescription.insert(END, "Issue Date:\t\t" + self.Issuedate.get() + "\n")
        self.txtPrescription.insert(END, "Exp Date:\t\t" + self.Expdate.get() + "\n")
        self.txtPrescription.insert(END, "Daily Dose:\t\t" + self.DailyDose.get() + "\n")
        self.txtPrescription.insert(END, "Blood Pressure:\t\t" + self.BloodPressure.get() + "\n")
        self.txtPrescription.insert(END, "Storage Advice:\t\t" + self.StorageAdvice.get() + "\n")
        self.txtPrescription.insert(END, "Patient Name:\t\t" + self.PatientName.get() + "\n")
        self.txtPrescription.insert(END, "Address:\t\t" + self.PatientAddress.get() + "\n")

    # ================= Clear =================
    def clear(self):
        self.Nameoftablets.set("")
        self.ref.set("")
        self.Dose.set("")
        self.NumberofTablets.set("")
        self.Lot.set("")
        self.Issuedate.set("")
        self.Expdate.set("")
        self.DailyDose.set("")
        self.sideEffect.set("")
        self.FurtherInformation.set("")
        self.StorageAdvice.set("")
        self.DrivingUsingMachine.set("")
        self.HowToUseMedication.set("")
        self.PatientId.set("")
        self.nhsNumber.set("")
        self.PatientName.set("")
        self.DateOfBirth.set("")
        self.PatientAddress.set("")
        self.BloodPressure.set("")
        self.Medication.set("")

        self.txtPrescription.delete("1.0", END)

    # ================= Exit =================
    def iExit(self):
        iExit = messagebox.askyesno("Hospital Management System", "Do you want to exit?")
        if iExit > 0:
            self.root.destroy()
            return

    # ================= Update =================
    def update_data(self):
        messagebox.showinfo("Update", "Update Function Working")

    # ================= Delete =================
    def delete(self):
        messagebox.showinfo("Delete", "Delete Function Working")                
        
        
            
            
            
if __name__ == "__main__":
    root = Tk()
    application = Hospital(root)
    root.mainloop()
    
           
                
        


      