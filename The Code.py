import customtkinter
from dotenv import load_dotenv
from customtkinter import *
import mysql.connector as sql
from PIL import Image, ImageTk
from tkinter import messagebox
import tkinter as tk
import webbrowser
from datetime import timedelta, date, datetime
import os
load_dotenv()
con=sql.connect(host=os.getenv("HOST"), 
                user=os.getenv("USER"), 
                passwd=os.getenv("PASSWD"), 
                database=os.getenv("DATABASE"))
cursor=con.cursor()

data=[]
labels=[]

desc=[]
f1=f2=f3=f4=f5=f6=f7=None


root=CTk()
root.geometry('500x500')
root.title('Save the World')
root.configure(fg_color='#C7FF5D')

root.resizable(False, False)


label1=''
label2=''

theuser='admin'

'''3BC81A'''

def main():
    
    def thinkcompost():
        
        window=CTkToplevel()
        
        window.lift()
        window.attributes('-topmost', True)
        window.grab_set()
        

        window.geometry('520x490')
        window.title('ThinkCompost')
        window.configure(fg_color='white')
        
        bg=ImageTk.PhotoImage(file='assets/moresunflowers.png')
        window.bg=bg
        
        canvas=tk.Canvas(window, width=550, height=225, bd=0, relief='ridge', highlightthickness=0)
        canvas.pack(fill='both', expand='True', padx=0, pady=0)
        canvas.create_image(0, -20, image=bg, anchor='nw')
        canvas.create_text(10,45, text='Think\nCompost.', font=('Arvo', 40), fill='white', anchor='nw')

        frame0=CTkFrame(window,fg_color='#FFFFF7', width=175)
        frame0.pack( fill='both', expand=True)

        labelx=CTkLabel(frame0, text='The Power of the Earth.', font=('Arvo', 20), text_color='#606060')
        labelx.pack(pady=10)
        
        labelx=CTkLabel(frame0, text='In the palm of your hand.', text_color='#737373',font=('Goudy Old Style', 15))
        labelx.place(x=195, y=33)

        labelx=CTkLabel(frame0, text='''All it takes is one composter and a sprinkle of magic. That’s all we began with. And now,
ThinkCompost™ is a thriving community which prepares treasures from waste, every day.

We owe the Earth a blood debt. And now we begin paying it off– in compost.

Get your own composter now.
And join this crew which saves the world in its own little ways.
'''
, text_color='#737373',font=('Goudy Old Style', 14))
        labelx.pack(pady=20)

        def compost():
            window.destroy()
            savetheworld()
        

        b3=CTkButton(frame0, text='Get', font=('Arvo', 15),
                     corner_radius=10, fg_color='#6ECFFF', hover_color='#B3FF2D', text_color='white',
                     cursor='hand2', command=compost)
        b3.pack()


    

    def savetheworld():
        global data,f1,f2,f3,f4,f5,f6,f7,desc, labels
        

        def yourorders():
            window.destroy()
            l=[]
            
            global theuser
            

            cancels=[]


                
            window1=CTkToplevel()
            root.attributes('-topmost', False)
            
        
            window1.focus_set()
            window1.grab_set()
        
            window1.lift()
            #window.setattributes('-topmost', True)
            window1.lift()
            
            window1.grab_set()
            
            

            window1.geometry('500x450')
            window1.title('The Past is Past')
            window1.configure(fg_color='white')



            history=CTkImage(Image.open('assets/history.png'), size=(35,35))
            CTkLabel(window1, image=history, text='').pack(pady=5)

            labelx=CTkLabel(window1, text='Your Orders', font=('Arvo', 28),text_color='#444343')
            labelx.pack(pady=3)
            
            frame1=CTkScrollableFrame(window1,fg_color='white')

            frame1.pack(expand=True, fill='both', padx=10,pady=7)
            
            cursor.execute(f"select * from orders where username='{theuser}' order by order_no desc;")
            data=cursor.fetchall()

            for j in range(len(data)):
                cancels.append(0)
                
            
            def show(i):
                x=i

                num, u, address, amt, day=data[i]

                date= datetime.strptime(day, '%B %d, %Y')
                today=date.today()

                if address[:16]==address:
                    text=address
                else:
                    text=address[:16]+'...'
                
                frame=CTkFrame(frame1, fg_color='#FEFDEB', height=145, corner_radius=15)
                frame.pack( fill='x', padx=15, pady=3, expand=True)
                frame.grid_propagate(False)

                frame.columnconfigure(0, weight=1)
                frame.columnconfigure(1, weight=1)
                

                
                frame.rowconfigure(0, weight=1)
                frame.rowconfigure(1, weight=1)
                frame.rowconfigure(2, weight=1)
                
                frame.rowconfigure(3, weight=1)
                frame.rowconfigure(4, weight=1)
                l[i]=frame

                CTkLabel(frame,fg_color='transparent', text='\nOrder Number', font=('Arvo',11 ),
                         text_color='#606060').grid(row=0, column=0, sticky='w', padx=15, pady=6)
                
                CTkLabel(frame, fg_color='transparent', text='Delivery Address', font=('Arvo',11 ),
                         text_color='#606060').grid(row=1, column=0, sticky='w', padx=15, pady=0.5)
                
                CTkLabel(frame, text='Total Amount', font=('Arvo',11 ),
                         text_color='#606060').grid(row=2, column=0, sticky='w', padx=15, pady=0.5)
                
                CTkLabel(frame, text='Delivery Date', font=('Arvo',11 ),
                         text_color='#606060').grid(row=3, column=0, sticky='w', padx=15, pady=0.5)

                def deets():
                    pop=CTkToplevel()
                    pop.title('From the Book of Records')
                    pop.grab_set()
                
                    pop.geometry('350x300')
                    pop.configure(fg_color='white')



                    summary=CTkImage(Image.open('assets/summary.png'), size=(35,35))

                    CTkLabel(pop, text='',image=summary,
                             text_color='#434343').pack(pady=4)

                    

                    CTkLabel(pop, text='Order Summary', font=('Arvo',18 ),
                             text_color='#434343').pack()
                    
                    frame=CTkScrollableFrame(pop, fg_color='white')
                    frame.pack(fill='both', expand=True, pady=10, padx=10)

                    cursor.execute(f"select * from order_details where order_no={num};")
                    data=cursor.fetchall()

                    frame.columnconfigure(0, weight=1)
                    frame.columnconfigure(1, weight=1)
                    frame.columnconfigure(2, weight=1)
                    

                    frame.rowconfigure(0, weight=1, uniform='x')

                    CTkLabel(frame, text='Description', font=('Arvo',11 ), text_color='#606060').grid(row=0, column=0)
                    CTkLabel(frame, text='Quantity', font=('Arvo',11 ),text_color='#606060').grid(row=0, column=1)
                    
                    CTkLabel(frame, text='Amount (₹)', font=('Arvo',11 ),text_color='#606060').grid(row=0, column=2)

                    row=0
                    for j in data:
                        
                        item=j[1]
                        qty=j[2]
                        amt=j[3]
                        
                        row+=1
                        
                        CTkLabel(frame, text=item, font=('Goudy Old Style',13), text_color='#696969').grid(row=row, column=0)
                        CTkLabel(frame, text=qty, font=('Goudy Old Style',13 ),text_color='#696969').grid(row=row, column=1)
                    
                        CTkLabel(frame, text=amt, font=('Goudy Old Style',13 ),text_color='#696969').grid(row=row, column=2)



                    

                    

                    
                button=CTkButton(frame, fg_color='#FFFCCF',
                                corner_radius=7, hover_color='#FFFBC4', text='View details',
                                font=('Arvo', 10), width=4, text_color='#AEAEAE', command=deets)

                button.grid(row=4, column=0, sticky='w', padx=15, pady=5)

                CTkLabel(frame, text='\n'+str(num), font=('Arvo',11.3 ),
                         text_color='#434343').grid(row=0, column=1, sticky='e', padx=10, pady=6)

                CTkLabel(frame, text=text, font=('Arvo',11.3 ),
                         text_color='#434343').grid(row=1, column=1,sticky='e', padx=10, pady=0.5)

                CTkLabel(frame, text='₹ '+str(amt), font=('Arvo',11.3 ),
                         text_color='#434343').grid(row=2, column=1,sticky='e', padx=10, pady=0.5)

                CTkLabel(frame, text=day, font=('Arvo',11.3 ),
                         text_color='#434343').grid(row=3, column=1,sticky='e', padx=10, pady=0.5)

                def delete():
                
                    choice=messagebox.askyesnocancel('Bad Idea', 'Are you sure you wish to cancel the order?', parent=root)
                    window1.focus_set()
                    
                    if choice:
                        cursor.execute(f"select * from order_details where order_no={num};")
                        data= cursor.fetchall()
                        
                        cursor.execute(f"delete  from orders where order_no={num};")
                        con.commit()
                        
                        cursor.execute(f"delete from order_details where order_no={num};")
                        con.commit()



                        for i in data:
                            item=i[1]
                            qty=i[2]

                            cursor.execute(f"update items set stock=stock+{qty} where item='{item}';")
                            con.commit()
                                  

                        l[x].destroy()
                    else:
                        pass

                if today>=date+timedelta(days=1):
                    CTkLabel(frame, text='Delivered', font=('Arvo',11)
                             ,text_color='white', fg_color='#23CD63',
                             corner_radius=7).grid(row=4, column=1, sticky='e', padx=10, pady=10)

                else:
                    
                    cancel=CTkButton(frame, text='Cancel order', font=('Arvo', 10.5), width=90, height=30,hover_color='#FDFFCD',
                                    corner_radius=7, fg_color='white', text_color='#FF2323',
                                    cursor='hand2', border_width=0, compound='right', command=delete)
                    if date-timedelta(days=1)>today:
                        pass
                    else:
                        cancel.configure(state='disabled', cursor='arrow', fg_color='#DADADA'
                                         , text_color='#5B5B5B')
                        
                    cancel.grid(row=4, column=1, padx=10, pady=5, sticky='e')

                

            for i in range(len(data)):
                l.append(0)
                show(i)
            

#    fg_color='#FE4646'    hover_color='#FF6F6F'    
            
        def receipt():
            window.destroy()
            
            global theuser

            def place():

                com=[]
                
                address=box1.get()
                if address=='Select address':
                    messagebox.showerror('The World Said No', 'Select address. Or add another.')
                    window1.focus_set()
                    
                else:

                    cursor.execute('select max(order_no) from orders;')
                    for i in cursor:
                        num=i[0]+1
                    
                    
                    total=0
                    
                    for i in range(7):
                        value=values[i]
                        
                        
                        if value!=0:

                            line="update items set stock=stock-{} where item='{}';".format(value[1], value[0])
                            com.append(line)
                            
                            amount=value[1]*value[2]
                            total+=amount

                            cursor.execute(f"insert into order_details values({num}, '{value[0]}', {value[1]}, {amount});")
                            con.commit()
                    
                    


                    cursor.execute(f"insert into orders values({num}, '{theuser}', '{address}', {total}, '{day}');")
                    con.commit()

                    for i in com:
                        cursor.execute(i)
                        con.commit()
                    

                    window1.destroy()
                    messagebox.showinfo('Hallelujah', 'Order placed. Your order number is {}.'.format(num))
                
                                    





                
            global labels
            values=[0,0,0,0,0,0,0]
            
            for i in range(7):
                a=int(labels[i].cget('text'))
                
                if a>0:
                    values[i]=(data[i][1], a, data[i][2])


            window1=CTkToplevel()

            root.attributes('-topmost', False)
        
            window1.focus_set()
            #window.attributes('-topmost', True)
            

            window1.geometry('500x500')
            window1.title('Receipt')
            window1.configure(fg_color='white')

            invoice=CTkImage(Image.open('assets/invoice.png'), size=(40,40))
            CTkLabel(window1, image=invoice, text='').pack(pady=5)

            labelx=CTkLabel(window1, text='Your Order', font=('Arvo', 30), text_color='#0f0f0f')
            labelx.pack(pady=3)

            frame=CTkScrollableFrame(window1, fg_color='white', corner_radius=10)
            frame.pack(fill='both', expand=True, padx=2,pady=10)

            frame.columnconfigure(0, weight=1)
            frame.columnconfigure(1, weight=1)
            frame.columnconfigure(2, weight=1)
            frame.columnconfigure(3, weight=1)

            frame.columnconfigure(0, weight=1, uniform='x')

            CTkLabel(frame, text='Description', font=('Arvo',13 ), text_color='#0f0f0f').grid(row=0, column=0)
            CTkLabel(frame, text='Quantity', font=('Arvo',13 ),text_color='#0f0f0f').grid(row=0, column=1)
            CTkLabel(frame, text='Unit Price (₹)', font=('Arvo',13 ),text_color='#0f0f0f').grid(row=0, column=2)
            CTkLabel(frame, text='Amount (₹)', font=('Arvo',13 ),text_color='#0f0f0f').grid(row=0, column=3)

            row=0
            total=0

            for i in range(7):
                value=values[i]
                if value!=0:
                    row+=1
                    amount=value[1]*value[2]
                    total+=amount
                    CTkLabel(frame, text=value[0], font=('Arvo',12 ), text_color='#696969').grid(row=row, column=0)
                    CTkLabel(frame, text=value[1], font=('Arvo',12 ),text_color='#696969').grid(row=row, column=1)
                    CTkLabel(frame, text=value[2], font=('Arvo',12 ),text_color='#696969').grid(row=row, column=2)
                    CTkLabel(frame, text=amount, font=('Arvo',12 ),text_color='#696969').grid(row=row, column=3)

                                       

            cursor.execute(f"select address from address where username='{theuser}';")
            l=[]
            for i in cursor:
                l.append(i[0])

            um1=StringVar(value='Select address')

            box1=CTkComboBox(window1, values=l, font=('Arvo', 10), dropdown_font=('Arvo', 10), dropdown_text_color='#0f0f0f',
                             text_color='#0f0f0f', button_color='#FFFFD0', border_color='#FFFFD0', button_hover_color='#FEFEC3',
                            fg_color='white', width=250, corner_radius=10, dropdown_fg_color='white',
                            dropdown_hover_color='#F0F0F0', variable=um1)


            labelx=CTkLabel(window1, text=f'Total Amount:     ₹ {total}', font=('Arvo', 28), text_color='#2B2B2B')
            labelx.pack(pady=10)

            box1.pack(pady=15)

            
            
            order=CTkButton(window1, text='Place Order', font=('Arvo', 13), width=160,
                            corner_radius=10, fg_color='#72F7E1', text_color='white', hover_color='#6DEED8',
                            cursor='hand2', border_width=0, compound='right', command=place)
            order.pack(pady=8)

            if total==0:
                order.configure(state='disabled')


            CTkLabel(window1, text='').pack(pady=2)           
                
            

        
        desc=['Give back to the Earth. Turn your waste to\n rich compost.',
             '25 bags made of fine recycled paper. ',
             '75 disposable gloves to do all your dirty work.',
             '1 kg of compost, fresh out of the ThinkComposter.',
             '20 pencils with seeds residing in each, waiting to\n be planted',
             '1 small circular birdbath to adorn your terrace.',
             '1 planter, dreaming of home. ']
             
        window=CTkToplevel()
        
        window.lift()
        root.attributes('-topmost', False)
        window.focus_set()
        window.grab_set()
        #window.attributes('-topmost', True)
        
        
        
        

        window.geometry('630x575')
        window.title('Save the World')
        window.configure(fg_color='white')

        bg=ImageTk.PhotoImage(file='assets/myworld.jpg')
        window.bg=bg
        
        canvas=tk.Canvas(window, width=650, height=140, bd=0, relief='ridge', highlightthickness=0)
        canvas.pack(fill='both', expand='True')
        canvas.create_image(1000,200, image=bg, anchor='e')
        canvas.create_text(10,10, text='Save the World.', font=('Arvo', 60), fill='white', anchor='nw')

        frame0=CTkFrame(window,fg_color='#FFFFF7', width=175)
        frame0.pack(side='left', fill='y')

        CTkLabel(frame1, text='', height=10).pack(pady=0)

        shop=CTkImage(Image.open('assets/cart.png'), size=(18,18))
        box=CTkImage(Image.open('assets/delivery.png'), size=(31,31))

        
        CTkLabel(frame0, text='').pack(pady=45)
        b1=CTkButton(frame0, text='', font=('Arvo', 12), image=box, width=55,
                    corner_radius=5, fg_color='transparent', text_color='#414141', hover_color='#FEFFC7',
                    cursor='hand2', border_width=0, compound='right', border_color='#FEFFC7', command=yourorders)
        


        b2=CTkLabel(frame0, text='Your Orders', font=('Goudy Old Style', 13),
                    corner_radius=5, fg_color='transparent', text_color='#505050',
                    cursor='hand2', compound='left')
        
        #b2.bind('<Enter>', lambda _: b2.configure(text_color='white', fg_color='#414141'))
        #b2.bind('<Leave>', lambda _: b2.configure(text_color='#414141', fg_color='white'))
        b2.pack(padx=3, pady=0)
        b1.pack(padx=3, pady=1)

        call=Image.open('assets/call.png')
        mail=Image.open('assets/mail.png')

        CTkLabel(frame1, text='').pack(pady=0.5)
        CTkLabel(frame0, text='').pack(pady=50)
        CTkLabel(frame0, text='Delivery by', font=('Arvo', 10), text_color='#696969').place(x=45, y=295)
        today=date.today()
        day=today + timedelta(days=5)
        day=day.strftime('%B %d, %Y')
        CTkLabel(frame0, text=day, font=('Arvo', 13), text_color='#606060').pack()
        

        #frame2=CTkFrame(window, height=40, fg_color='black')
        #frame2.pack(expand=True, fill='x', side='bottom')
        
        CTkLabel(frame0, text=' raafeyaziz@gmail.com', image=CTkImage(mail, size=(13,13)), compound='left',
                 font=('Goudy Old Style', 13, 'underline'), text_color='#737373').pack(pady=3,padx=10, side='bottom')
        

        frame=CTkScrollableFrame(window, fg_color='#F6F6F6', corner_radius=10)
        frame.pack(expand=True, fill='both', side='top')

        cursor.execute('select * from items;')
        data=cursor.fetchall()


        #f1=f2=f3=f4=f5=f6=f7=f8=None
        
        #labels=[f1,f2,f3,f4,f5,f6,f7]
        
        labels=[]

        def CreateFrame(i):
            global data, desc,f1,f2,f3,f4,f5,f6,f7, labels
            frame2=CTkFrame(frame, fg_color='white', height=100, corner_radius=15)
            frame2.pack(fill='x', padx=1, pady=6)
            frame2.grid_propagate(False)
            
            frame0=CTkFrame(frame2, fg_color='white', width=310, height=105, corner_radius=15)
            frame0.pack(side='left', fill='y', padx=3,pady=3, expand=True)
            frame0.grid_propagate(False)
            
            
            frame1=CTkFrame(frame2, fg_color='white', height=100, corner_radius=15)
            frame1.pack(side='left', fill='y', padx=3, pady=3, expand=True)
            frame1.grid_propagate(False)

            frame0.columnconfigure(0, weight=1)
            
            frame1.columnconfigure(0, weight=1)
            frame1.columnconfigure(1, weight=1)
            frame1.columnconfigure(2, weight=1)

            
            frame0.rowconfigure(0, weight=3)
            frame0.rowconfigure(1, weight=2)
            frame0.rowconfigure(2, weight=2)

            
            frame1.rowconfigure(0, weight=2, uniform='x')
            frame1.rowconfigure(1, weight=3, uniform='y')
            frame1.rowconfigure(2, weight=2, uniform='x')


            




            f2name=CTkLabel(frame0, text=data[i][1]+'.', font=('Arvo', 21), text_color='black')
            f2name.grid(row=0, column=0, sticky='w', padx=10, pady=5)

            f2desc=CTkLabel(frame0, text=desc[i],
                            font=('Goudy Old Style', 13), text_color='#696969', justify='left')
            f2desc.grid(row=1, column=0, padx=10, pady=5, sticky='w')


            f2price=CTkLabel(frame1, text='₹ {}'.format(str(data[i][2])), font=('Arvo', 13), text_color='black')
            f2price.grid(row=0, column=0, columnspan=3)

            def increase():
                val=int(labels[i].cget('text'))
                labels[i].configure(text=val+1)
                f2minus.configure(state='normal')

                if val+1>=data[i][3]:
                    f2plus.configure(state='disabled')

                
            def decrease():
                        
                val=int(labels[i].cget('text'))
                labels[i].configure(text=val-1)
                f2plus.configure(state='normal')
                
                if val-1==0:
                    f2minus.configure(state='disabled')

            f2minus=CTkButton(frame1, text='-', font=('Arvo', 15), width=27, height=27,
                        corner_radius=8, fg_color='#64EB8F', text_color='white', hover_color='#32E86C',
                        cursor='hand2', border_width=0, command=decrease, state='disabled')

            f2minus.grid(row=1, column=0)
            
            f2plus=CTkButton(frame1, text='+', font=('Arvo', 15), width=27, height=27,
                        corner_radius=8, fg_color='#64EB8F', text_color='white', hover_color='#32E86C',
                        cursor='hand2', border_width=0, command=increase)
            f2plus.grid(row=1, column=2)

            stock=CTkLabel(frame0, text='In stock: {}'.format(data[i][3]), font=('Arvo', 12),
                           padx=10, text_color='#696969')
            stock.grid(row=2, column=0, padx=5, pady=5, sticky='w')

            labels[i]=CTkLabel(frame1, text=0, font=('Arvo', 12), text_color='black',
                           fg_color='transparent')
            labels[i].grid(row=1, column=1)


        for i in range(len(data)):
            labels.append(0)
            CreateFrame(i)
            
        checkout=CTkImage(Image.open('assets/checkout.png'), size=(20,18))
        order=CTkButton(frame, text='Checkout', font=('Arvo', 13), width=160,
                    corner_radius=10, fg_color='#72F7E1', text_color='white', hover_color='#6DEED8',
                    cursor='hand2', border_width=0, compound='right', command=receipt)
        order.pack(pady=4)
        


   
    def alchemy():

        def slider(e):
            a=round(float(e),1)
            label.configure(text=a)
            labelx.configure(text=round(13*a, 2))

        def press():
            window.destroy()
            pick()
            
 
        window=CTkToplevel(root)
        root.attributes('-topmost', False)
        window.focus_set()
        window.grab_set()
        #window.attributes('-topmost', True)
        #window.after_idle(root.attributes,'-topmost',False)

        window.geometry('530x530')
        window.title('Alchemy')
        window.configure(fg_color='white')

        bg=ImageTk.PhotoImage(file='assets/newspaper.jpg')
        window.bg=bg

        window.lift()
        
        canvas=tk.Canvas(window, width=500, height=180, bd=0, relief='ridge', highlightthickness=0)
        canvas.pack(side='bottom', fill='both', expand='True')
        canvas.create_image(-100,-100, image=bg, anchor='nw')
        canvas.create_text(10,10, text='Alchemy.', font=('Arvo', 70), fill='white', anchor='nw')

        CTkLabel(window, text='').pack(pady=2)

        labelx=CTkLabel(window, text=0.0, font=('Arvo', 69))
        labelx.pack(pady=0)
        
        labely=CTkLabel(window, text='₹', font=('Arvo', 26), text_color='#898989')
        labely.pack(pady=0)

        CTkLabel(window, text='').pack(pady=0)

        frame2=CTkFrame(window, fg_color='#FCFFD9', corner_radius=10)
        frame2.pack(pady=18, padx=20, fill='both', expand=True)

        s=CTkSlider(frame2, from_=0, to=500, width=250, height=17, 
                    fg_color='#ECECEC',
                    button_color='#00C054',
                    progress_color='#00C054',
                    button_hover_color='#ECECEC', command=slider)
        frame2.columnconfigure(0, weight=1)
        frame2.columnconfigure(1, weight=2)
        frame2.columnconfigure(2, weight=1)

        frame2.rowconfigure(0, weight=6)
        frame2.rowconfigure(1, weight=2)
        frame2.rowconfigure(2, weight=1)
        
        s.grid(row=0, column=1)
        s.set(0)

        label=CTkLabel(frame2, text=0,
                       font=('Arvo', 30), text_color='black', compound='left')
        
        label.grid(row=1, column=1, sticky='s')
        CTkLabel(frame2, text='kilograms', font=('Arvo', 15),
                 text_color='#898989').grid(row=2, column=1, sticky='n')
        
        CTkLabel(frame2, text='0', font=('Arvo', 15),
                 text_color='black').grid(row=0, column=0, sticky='e')
        
        CTkLabel(frame2, text='500', font=('Arvo', 15),
                 text_color='black').grid(row=0, column=2, sticky='w')

        CTkLabel(window, text='''Under Alchemy™, we purchase newspaper and related paper commodities from you.
Calculate the exact exchange rate, from paper to currency, and order a pickup.''',
                 font=('Goudy Old Style', 13), text_color='#737373').pack(pady=5)

        b=CTkButton(window, text='Request Pickup', font=('Arvo', 11.2),
                    corner_radius=10, fg_color='#FCFFD9', height=35,
                    hover_color='#FAFFC5', text_color='#686868',
                    cursor='hand2', command=press, border_color='#FAFFC5', border_width=1)

        b.pack(pady=10)


        

        

        

    def addaddress():
        

        def getadd():
            global theuser
            address=entry1.get()
            pincode=entry2.get()

            if address=='':
                messagebox.showerror('Not allowed lol', 'Required field is missing')
                entry1.configure(border_color='red')
                
            else:
                cursor.execute(f"insert into address values('{theuser}', '{address}', '{pincode}');")
                con.commit()
                messagebox.showinfo('Now We Know', 'Address saved.')
                window.destroy()
                
        window=CTkToplevel()
        
        window.lift()
        window.attributes('-topmost', True)

        window.geometry('400x400')
        window.title('User Information')

        bg=ImageTk.PhotoImage(file='assets/red.jpg')
        window.bg=bg
        
        canvas=tk.Canvas(window, width=400, height=65, bd=0, relief='ridge', highlightthickness=0)
        canvas.pack(fill='x')
        canvas.create_image(0,0, image=bg, anchor='nw')
        canvas.create_text(5,17, text='Where Are You?', font=('Arvo', 25), fill='white', anchor='nw')

        frame=CTkFrame(window,fg_color='white', corner_radius=0)
        frame.pack(expand=True, fill='both')

        location=Image.open('assets/location.png')
        CTkLabel(frame, text='').pack(pady=3)

        label=CTkLabel(frame, text=' Your Address', image=CTkImage(location, size=(15,15)),
                       font=('Arvo', 15), text_color='black', compound='left')
        label.pack( pady=7)


        CTkLabel(frame, text='To better your surroundings, we need to know where you are.',
                 font=('Goudy Old Style', 14), text_color='#737373').pack(pady=2)

        entry1=CTkEntry(frame, fg_color='white', font=('Microsoft YaHei UI Light', 12), placeholder_text='Street Address*',
        corner_radius=5, text_color='black', width=300, border_color='#8C7FFF', border_width=1)
        entry1.pack(pady=5)
        
        entry2=CTkEntry(frame, fg_color='white', font=('Microsoft YaHei UI Light', 12), placeholder_text='Pincode',
        corner_radius=5, text_color='black', width=300, border_color='#8C7FFF', border_width=1)
        entry2.pack(pady=5)

        more=Image.open('assets/plus.png')

        address=CTkButton(frame, text='Add', image=CTkImage(more, size=(15,15)), font=('Arvo', 12),
                         corner_radius=10, fg_color='#FFF9EB', hover_color='#FAFFD2', text_color='black',
                         cursor='hand2', width=110, command=getadd, border_width=0, compound='right')
        
        address.pack(pady=7)

    
    def pick():

        def pickup():
            global theuser
            bd=c1.get()
            nbd=c2.get()
            n=c3.get()
            address=box1.get()
            time=box2.get()

            if address=='Select address' or time=='Select slot':
                messagebox.showerror('no lol', 'Required field(s) are missing')
                window.focus_set()
                
            else:

                s=''
                if bd:
                    s+='Biodegradable, '
                if nbd:
                    s+='Non-biodegradable, '
                if n:
                    s+='Newspapers, '

                s=s[:-2]
                cursor.execute(f"insert into pickup values('{theuser}', '{address}', '{tomorrow}', '{time}', '{s}')")
                con.commit()

                messagebox.showinfo("It's done", "Pickup requested")
                window.destroy()

            
            
            
        
        window=CTkToplevel()
        
        window.lift()
        root.attributes('-topmost', False)
        window.focus_set()
        window.grab_set()
        window.configure(fg_color='white')

        window.geometry('550x550')
        window.title('Wasted Away')

        bg=ImageTk.PhotoImage(file='assets/yellow.jpg')
        window.bg=bg
        
        canvas=tk.Canvas(window, width=550, height=120, bd=0, relief='ridge', highlightthickness=0)
        canvas.pack(expand=True, fill='both')
        canvas.create_image(0,-50, image=bg, anchor='nw')
        canvas.create_text(20,20, text='Pickups.\nAt Your Doorstep.', font=('Arvo', 40), fill='white', anchor='nw')
        

        label=CTkLabel(window, text=''' Our people  venture out every morning to  collect waste from every doorstep– and, with
their magic, transfigure it into treasure. Collection  plans  are made every dawn, and  so
you can only schedule pickups for the next day (also because the calendar widget looked
terrible). ''', font=('Goudy Old Style', 14), text_color='#838383', justify= 'left')

        label.pack(pady=8)

        today=date.today()
        now=datetime.now()
        now=str(now.time())

        if int(now[0:2])<5:
            tomorrow=today
        else:
            tomorrow= today+timedelta(days=1)

        tomorrow=tomorrow.strftime('%B %d, %Y')


        cursor.execute(f"select count(username) from pickup where username='{theuser}' and day='{tomorrow}';")

        val=cursor.fetchall()
        val=val[0][0]

        label=CTkLabel(window, text=val, font=('Arvo', 18), text_color='black')
        label.pack(pady=0, ipady=0)

        if val==1:
            text='Pickup requested for tomorrow.'
        else:
            text='Pickups requested for tomorrow.'

        label=CTkLabel(window, text=text, font=('Arvo', 11), text_color='#838383')
        label.pack(ipady=0)

        




        frame=CTkScrollableFrame(window,fg_color='#FEFFF4')
        frame.pack(expand=True, fill='both', padx=10,pady=7)

        truck=Image.open('assets/truck.png')
        CTkLabel(frame, image=CTkImage(truck, size=(40,40)),text='').pack(pady=2)




        label=CTkLabel(frame, text='Schedule pickup for', font=('Arvo', 12), text_color='#838383')
        label.pack(pady=0)

        label=CTkLabel(frame, text=tomorrow, font=('Arvo', 16), text_color='black')
        label.pack(pady=0)

        CTkLabel(frame, text='').pack(pady=2)

        cursor.execute(f"select address from address where username='{theuser}';")
        l=[]
        for i in cursor:
            l.append(i[0])

        um1=StringVar(value='Select address')

        box1=CTkComboBox(frame, values=l, font=('Arvo', 10), dropdown_font=('Arvo', 10), text_color='#606060',
                         button_color='#FFFFB8', border_color='#FFFFB8', button_hover_color='#FFFFB8',
                         fg_color='white', width=250, corner_radius=10, dropdown_fg_color='white',
                         dropdown_hover_color='#F0F0F0', variable=um1, dropdown_text_color='#606060')
        box1.pack(pady=3)

        um2=StringVar(value='Select slot')

        slots=['6am - 9am', '9am - 12pm', '12pm - 3pm']
        
        box2=CTkComboBox(frame, values=slots, font=('Arvo', 10), dropdown_font=('Arvo', 10),text_color='#606060',
                         button_color='#FFFFB8', border_color='#FFFFB8', button_hover_color='#FFFFB8',
                         fg_color='white', width=250, corner_radius=10, dropdown_fg_color='white',
                         dropdown_hover_color='#F0F0F0', variable=um2, dropdown_text_color='#606060')
        box2.pack(pady=3)
        
        CTkLabel(frame, text='').pack(pady=2)

        label=CTkLabel(frame, text='Specify type of waste', font=('Arvo', 14), text_color='black')
        label.pack(pady=1)
        
        CTkLabel(frame, text='Select all that apply. You can dispose of more than one kind of waste',
                 font=('Goudy Old Style', 12),
                 text_color='#838383').pack(pady=2)

        CTkLabel(frame, text='').pack(pady=10)

        c1=CTkCheckBox(frame, text='Biodegradable', font=('Goudy Old Style', 13),
                       text_color='black', checkbox_width=20, checkbox_height=20, fg_color='#FF6262'
                       , border_width=1, hover_color='#FFA4A4')
        c1.place(x=90, y=300)

        c2=CTkCheckBox(frame, text='Non–biodegradable', font=('Goudy Old Style', 13),
                       text_color='black', checkbox_width=20, checkbox_height=20, fg_color='#FF6262'
                       , border_width=1, hover_color='#FFA4A4')
        c2.place(x=200, y=300)       

        c3=CTkCheckBox(frame, text='Newspaper', font=('Goudy Old Style', 13),
                       text_color='black', checkbox_width=20, checkbox_height=20, fg_color='#FF6262'
                       , border_width=1, hover_color='#FFA4A4')
        c3.place(x=340, y=300)
        

        label=CTkLabel(frame, text='We charge a nominal fee of ₹30 so that we can \
continue saving the world.\n But you can choose to contribute further. For the world. Always.\n',
                       font=('Goudy Old Style', 14), text_color='#838383')
        label.pack(pady=10)

        b=CTkButton(frame, text='Request Pickup', font=('Arvo', 11.2),
                         corner_radius=10, fg_color='#FFFFB8', hover_color='#FFFB79', text_color='#686868',
                         cursor='hand2', command=pickup, border_color='#FFFB79', border_width=1)
        b.pack()
        



        

    
        
        
        
    
    root.geometry('800x675')
    root.configure(fg_color='white')
    label1.destroy()
    label2.destroy()
    
    bg=ImageTk.PhotoImage(file='assets/be gone.png')
    root.bg=bg
    
    canvas=tk.Canvas(root, width=750, height=220, bd=0, relief='ridge', highlightthickness=0)
    canvas.pack(fill='both')
    canvas.create_image(0,0, image=bg, anchor='nw')
    canvas.create_text(5,25, text='Indisposed.', font=('Arvo', 75), fill='white', anchor='nw')


    frame0=CTkFrame(root,fg_color='white', height=25, corner_radius=0)
    frame0.pack(side='top', fill='x')

    time=Image.open('assets/time.png')

    
    sched=CTkButton(frame0, image=CTkImage(time, size=(14,14)), fg_color='transparent',
                    corner_radius=6, hover_color='#FAFFD2', text='Schedule Pickup',
                    font=('Arvo', 11), width=10, text_color='#6C6C6C', command=pick)
    sched.pack(side='right', padx=3, pady=2)
    

    label=CTkLabel(frame0, text='|', font=('Arvo', 13), text_color='black',
                   compound='right')
    label.pack(side='right')


    plus=Image.open('assets/plus.png')


    add=CTkButton(frame0, image=CTkImage(plus, size=(13,13)), fg_color='transparent',
                  corner_radius=6, hover_color='#FAFFD2', text='Add Address', font=('Arvo', 11),
                  width=10, text_color='#6C6C6C', command=addaddress)
    add.pack(side='right', padx=3, pady=2)

    
    
    frame1=CTkFrame(root,fg_color='#FFFDF3', width=150)
    frame1.pack(side='left', fill='y')

    frame=CTkScrollableFrame(root, fg_color='white')
    frame.pack(expand=True, fill='both', side='top')

    image=Image.open('assets/better leaf.png') 


    label=CTkLabel(frame, text='The Future is Green ', image=CTkImage(image, size=(30,30)),
                   font=('Arvo', 28), text_color='#005B00',
                   compound='right')
    label.pack(pady=10)

    label=CTkLabel(frame, text= '''The future is a palette of infinite possibilities. The way things are, it looks painted
crimson, amber and ash– the colors of death and of annihilation. But at
Indisposed, we believe the future can be green. And with us, you have the same
belief– the same hope– too.

But the future isn’t going to paint itself. We have the brush. And the palette.
Together, hero, we shall save the world.'''
                   , font=('Goudy Old Style', 17), text_color='#838383', justify='left')
    label.pack(pady=2, padx=2)

    label=CTkLabel(frame, text='      What We Do ', font=('Arvo', 20), text_color='black', justify='left')
    label.pack( pady=12, anchor='w')

    label=CTkLabel(frame, text= '''Founded  from  the  vision  of a  three high–schoolers   who  wanted  to  make  a
difference, Indisposed has come a long way. We talk of balance– of emotions,  of
nature, of ecosystems. All plastic conspires to threaten that balance. And we try to
foil its plans, every day. Here we tell you our secret.

• Waste of all kinds is collected from every doorstep that calls to us
• That waste is segregated and thereafter composted or recycled
• Our compost supports thousand of truly Indian pastures
• No plastic is allowed to remain unrecycled'''
                   , font=('Goudy Old Style', 17), text_color='#838383', justify='left')

    label.pack(pady=2)

    label=CTkLabel(frame, text='      What You Can Do ', font=('Arvo', 20), text_color='black', justify='left')
    label.pack( pady=12,padx=2, anchor='w')

    label=CTkLabel(frame, text= '''Anything. You can do anything. But saving the world requires streamlining your
efforts. Specifically, you can:

• Schedule pickup for your waste
• Dabble in Alchemy™ and convert paper to currency. Like magic. 
• Enrich the soil, and ThinkCompost™
• Get your equipments in place to Save The World™.

Stay relentless, hero. The world is counting on you. 
'''
                   , font=('Goudy Old Style', 17), text_color='#838383', justify='left')

    label.pack(pady=2, padx=2)

    CTkLabel(frame, text='', height=100).pack()

    b1=CTkButton(frame, text='Alchemy™', font=('Arvo', 13),
                     corner_radius=10, fg_color='#FFFCBE', hover_color='#FCF9A9', text_color='#606060',
                     cursor='hand2', width=160, height=40, command=alchemy)
    b1.place(x=10, y=730)
    
    b2=CTkButton(frame, text='ThinkCompost™', font=('Arvo', 13),
                     corner_radius=10, fg_color='#FFFCBE', hover_color='#FCF9A9', text_color='#606060',
                     cursor='hand2', width=160, height=40, command=thinkcompost)
    b2.place(x=190, y=730)
    
    b3=CTkButton(frame, text='Save the World™', font=('Arvo', 13),
                     corner_radius=10, fg_color='#FFFCBE', hover_color='#FCF9A9', text_color='#606060',
                     cursor='hand2', width=160, height=40, command=savetheworld)
    b3.place(x=370, y=730)
    


    label=CTkLabel(frame1, text='The Great Beyond', font=('Arvo', 15), text_color='black')
    label.pack(padx=5, pady=15)

    def harvest():
        webbrowser.open(r'https://www.treehugger.com/beginners-guide-to-rainwater-harvesting-5089884',autoraise=True)
        
    def plastic():
        webbrowser.open(r'https://sciencehistory.org/education/\
classroom-activities/role-playing-games/case-of-plastics/science-of-plastics/',autoraise=True)

    def vermicompost():
        webbrowser.open(r'https://rodaleinstitute.org/science/articles/vermicomposting-for-beginners/',autoraise=True)

    def damned():
        webbrowser.open(r'https://wwf.panda.org/discover/our_focus/freshwater_practice/\
freshwater_inititiaves/living_european_rivers_initiative/rivers_unlocked/whats_wrong_with_dams/',autoraise=True)

    def light():
        webbrowser.open(r'https://www.youtube.com/watch?v=dQw4w9WgXcQ',autoraise=True)

    def arts():
        webbrowser.open(r'https://www.earthday.org/7-tips-to-recycle-better/',autoraise=True)
    

    l0=CTkButton(frame1, text='Harvest rainwater', font=('Goudy Old Style', 15, 'underline'),
                     corner_radius=7, fg_color='transparent', hover_color='#F9FFCD', text_color='#4A94FF', width=175,
                     cursor='hand2', anchor='w', command=harvest)

    l0.pack(padx=3, pady=7)

    l1=CTkButton(frame1, text='Chemistry of Plastic', font=('Goudy Old Style', 15, 'underline'),
                     corner_radius=7, fg_color='transparent', hover_color='#F9FFCD', text_color='#4A94FF', width=175,
                     cursor='hand2', anchor='w',command=plastic)

    l1.pack(padx=3, pady=7)
    
    l2=CTkButton(frame1, text='Vermicomposting', font=('Goudy Old Style', 15, 'underline'),
                     corner_radius=7, fg_color='transparent', hover_color='#F9FFCD', text_color='#4A94FF', width=175,
                     cursor='hand2', anchor='w',command=vermicompost)

    l2.pack(padx=3, pady=7)

    l3=CTkButton(frame1, text='Dams of the Damned', font=('Goudy Old Style', 15, 'underline'),
                     corner_radius=7, fg_color='transparent', hover_color='#F9FFCD', text_color='#4A94FF', width=175,
                     cursor='hand2', anchor='w', command=damned)

    l3.pack(padx=3, pady=7)

    l4=CTkButton(frame1, text='The Better Light', font=('Goudy Old Style', 15, 'underline'),
                     corner_radius=7, fg_color='transparent', hover_color='#F9FFCD', text_color='#4A94FF', width=175,
                     cursor='hand2', anchor='w', command=light)

    l4.pack(padx=3, pady=7)

    l5=CTkButton(frame1, text='Arts of Recycling', font=('Goudy Old Style', 15, 'underline'),
                     corner_radius=7, fg_color='transparent', hover_color='#F9FFCD', text_color='#4A94FF', width=175,
                     cursor='hand2', anchor='w', command=arts)

    l5.pack(padx=3, pady=7)


    def signout():
        frame0.destroy()
        frame1.destroy()
        canvas.destroy()
        frame.pack_forget()

        home()
        

    exits=Image.open('assets/exit.png')

    logout=CTkButton(frame1, text='SIGN OUT', image=CTkImage(exits, size=(15,15)), font=('Ubuntu', 12),
                     corner_radius=10, fg_color='white', hover_color='#FAFFD2', text_color='black',
                     cursor='hand2', width=110, command=signout, border_color='black', border_width=1)

        

    time=Image.open('assets/time.png')
    
    CTkLabel(frame1, text='', height=0.1, width=0).pack(pady=0.1, side='bottom')
    
    logout.pack(side='bottom', pady=1)
    
    
    label=CTkLabel(frame1, text='Current user: {}'.format(theuser), font=('Arvo', 10), text_color='#686868')
    label.pack(padx=5, pady=0, side='bottom')
    


    

    
''' 
    back=CTkLabel(root, text='', image=CTkImage(bg, size=(750, 500)))
    back.place(x=0,y=0)

    name=CTkLabel(root, text='Indisposed.', font=('Arvo', 35), text_color='white')
    name.pack()
    frame=CTkFrame(back, fg_color='white', height=750, width=750)
    frame.place(x=0,y=100)'''

def home():
    global label1, label2
    root.geometry('500x500')
    root.configure(fg_color='#C7FF5D')
    
#C7FF5D  
    label1=CTkLabel(root, text='Indisposed.', font=('Arvo', 35), text_color='white')
    label1.pack(pady=1)
    
    label2=CTkLabel(root, text='THE FUTURE IS GREEN', font=('Arvo', 16), text_color='white', fg_color='#7AFF5D', corner_radius=10, cursor='heart')
    label2.pack()

    label3=CTkLabel(root, text='', height=7)
    label3.pack(pady=0)
    
    frame=CTkFrame(master=root, fg_color='white', corner_radius=0)
    frame.pack(padx=0, pady=0, fill='both', expand=True)

    def signin():

        def blogin():
            
            global theuser
            '''
            sinframe.destroy()
            canvas.destroy()
            main()
            return
            '''
            
            
            user=entry1.get()
            password=entry2.get()

            cursor.execute('select username, password from users;')
            data=cursor.fetchall()
            for i in data:
                if user==i[0]:
                    if password==i[1]:
                        entry1.configure(border_color='#88FF88')
                        entry2.configure(border_color='#88FF88')
                        sinframe.destroy()
                        theuser=user
                        canvas.destroy()
                        main()
                        break
                    else:
                        messagebox.showerror('Login failed', 'Incorrect password')
                        entry2.configure(border_color='red')
                        break
            else:
                messagebox.showerror('Login failed', 'Username does not exist')
                entry1.configure(border_color='red')
                           
            
        frame.destroy()
        label1.destroy()
        label2.destroy()
        label3.destroy()

        root.geometry('750x500')
        root.configure(fg_color='white')

        bg=ImageTk.PhotoImage(file='assets/tress.png')
        root.bg=bg
        
        canvas=tk.Canvas(root, width=600, height=500, bd=0, relief='ridge', highlightthickness=0)
        canvas.pack(side='left', fill='both')
        canvas.create_image(0, 0, image=bg, anchor='nw')
        #canvas.create_text(10,10, text='Alchemy.', font=('Arvo', 50), fill='white', anchor='nw')
        
        sinframe=CTkFrame(master=root, fg_color='white')
        sinframe.pack(expand=True, fill='both', padx=0, pady=5)

        CTkLabel(sinframe, text='').pack(pady=3)

        labell=CTkLabel(sinframe, text='Never too late.', font=('Arvo', 30), text_color='black')
        labell.pack(pady=0)
        
        labell=CTkLabel(sinframe, text='Sign in now and paint the world green.',
                        font=('Goudy Old Style', 12), text_color='#A4A4A4')
        labell.pack(pady=0)

        CTkLabel(sinframe, text='').pack(pady=3)


        login=Image.open('assets/leaf.png')
        label=CTkLabel(sinframe, text='', image=CTkImage(login, size=(50,50)), compound='left')
        label.pack(pady=15)


        entry1=CTkEntry(sinframe, fg_color='white', font=('Microsoft YaHei UI Light', 13), placeholder_text='Username',
                    corner_radius=5, text_color='black', width=230, border_color='#8C7FFF', border_width=1)
        entry1.pack(pady=5)

        entry2=CTkEntry(sinframe, fg_color='white', font=('Microsoft YaHei UI Light', 13), placeholder_text='Password',
                    corner_radius=5, text_color='black', width=230, border_color='#8C7FFF', border_width=1, show='*')
        entry2.pack(pady=5)

        finish=CTkButton(sinframe, text='', font=('Arvo', 13), image=CTkImage(Image.open('assets/arrow.png'), size=(16,16)),
                     corner_radius=5, fg_color='#FEFFD2', hover_color='#FEFFC2', text_color='white',
                     cursor='hand2', command=blogin)
        
        finish.pack(padx=5, pady=8)

        button=CTkButton(sinframe, text="Don't have an account?\nSign up instead", font=('Goudy Old Style', 12.5
                                                                                         ),
                          fg_color='transparent', text_color='#9C77FF', hover_color='#FBF9F0', command=signup)
        button.pack(pady=0)

        #art=Image.open('laptop.jpg')
        #arts=Image.open('student.jpg')
        #CTkLabel(sinframe, text='', image=CTkImage(arts, size=(225, 150))).pack(pady=7, anchor='e')
        #CTkLabel(sinframe, text='', image=CTkImage(art, size=(210, 170))).place(x=5, y=250)
        
        


        
        
    recycle=Image.open('assets/cycle.png')
    b1=b1=CTkButton(frame, text='Sign In',image=CTkImage(recycle, size=(17,17)), font=('Arvo', 15),
                    corner_radius=12, fg_color='#FFD156', hover_color='#B3FF2D', text_color='white',
                    cursor='hand2', command=signin)
    b1.place(x=167, y=140)

    earth=Image.open('assets/earth.png')

    b2=CTkButton(frame, text='Sign Up',image=CTkImage(earth, size=(17,17)), font=('Arvo', 15),
                 corner_radius=12, fg_color='#FF2020', hover_color='#B3FF2D', text_color='white',
                 cursor='hand2', command=signup)
    b2.place(x=167, y=180)

    label=CTkLabel(frame, text="Don't have an account? \nSign up now to start saving the world!", font=('Arvo', 10), text_color='#5F5F5F')
    label.place(x=150, y=215)


def signup():

    def finish():
        global cursor
        user=entry2.get()
        passwd=entry3.get()
        fname=entry0.get()
        lname=entry1.get()

        if '' in (user, passwd, fname):
            messagebox.showerror('Not allowed', 'Required field(s) are missing.')
            
        else:
            
            cursor.execute('select username from users;')
            data=cursor.fetchall()
            for i in data:
                
                if user==i[0]:
                    messagebox.showerror('Shoo', 'Username already exists. Choose another.')
                    break
            else:
                cursor.execute(f"insert into users values('{fname}', '{lname}','{user}', '{passwd}');")
                con.commit()
                messagebox.showinfo('Finished', 'Sign up succesful! Proceed to sign in.')
                
                root.destroy()
            
                

        
    root=CTkToplevel()
    
    root.lift()
    root.attributes('-topmost', True)
    
    root.geometry('350x350')
    root.title('Sign Up')
    
    
    frame=CTkFrame(master=root, fg_color='white')
    frame.pack(padx=0, pady=0, fill='both', expand=True)

    user=Image.open('assets/user.png')
    

    label=CTkLabel(frame, text=" User Information", image=CTkImage(user, size=(13,13)), font=('Arvo', 15), text_color='black', compound='left')
    label.pack()


    labell=CTkLabel(frame, text="Set your username. \nSo when the world is saved, we'll know who did it.",
                    font=('Goudy Old Style', 12), text_color='#A4A4A4')

    labell.pack()

    CTkLabel(frame, text='').pack(pady=7.5)


    entry0=CTkEntry(frame, fg_color='white', font=('Microsoft YaHei UI Light', 13), placeholder_text='First Name',
                    corner_radius=5, text_color='#6D6D6D', width=120, border_color='#8C7FFF', border_width=1)
    entry0.place(x=50, y=70)
    
    entry1=CTkEntry(frame, fg_color='white', font=('Microsoft YaHei UI Light', 13), placeholder_text='Last Name',
                    corner_radius=5, text_color='#6D6D6D', width=120, border_color='#8C7FFF', border_width=1)
    entry1.place(x=179, y=70)

    

    entry2=CTkEntry(frame, fg_color='white', font=('Microsoft YaHei UI Light', 13), corner_radius=5, placeholder_text='Enter username',
                    text_color='#6D6D6D', width=250, border_color='#8C7FFF', border_width=1)
    entry2.pack(padx=5, pady=3)

    entry3=CTkEntry(frame, fg_color='white', font=('Microsoft YaHei UI Light', 13), corner_radius=5, placeholder_text='Enter password',
                    text_color='#6D6D6D', width=250, border_color='#8C7FFF', border_width=1)
    entry3.pack(padx=5, pady=3)

    check=Image.open('assets/signup.png')
    
    finish=CTkButton(frame, text='', image=CTkImage(check, size=(15,15)), font=('Arvo', 13),
                     corner_radius=6, width=80, fg_color='#5CFAFA', hover_color='#B3FF2D', text_color='white',
                     cursor='hand2', command=finish)
    finish.pack(padx=5, pady=17)

    globe=Image.open('assets/globe.jpg')
    CTkLabel(frame, text='', image=CTkImage(globe, size=(100,100))).pack()

    
home()

#set_default_color_theme('green')


root.mainloop()
