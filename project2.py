# -*- coding: utf-8 -*-
"""
Created on Tue Dec 23 21:22:24 2025

@author: ACER
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
import random
from datetime import datetime



#%% 
class MyApp(App):

 
    def build(self):
        self.root_screen = BoxLayout(orientation="vertical")
        self.menu()
        return self.root_screen


    def menu(self, *args):
        self.root_screen.clear_widgets()

        menu = GridLayout(
            cols=2,
            spacing=20,
            padding=20,
            size_hint_y=None
        )
        menu.bind(minimum_height=menu.setter("height"))


        menu.add_widget(self.make_button("Number Guessing Game", self.open_NumberGuessingGame))

        menu.add_widget(self.make_button("Random Number Generator", self.open_RandomNumberGenerator))
        
        menu.add_widget(self.make_button("Note", self.open_Note))
        menu.add_widget(self.make_button("Even / Odd Checker", self.open_Checker))
        menu.add_widget(self.make_button("Multiplication Table", self.open_MultiplicationTable))
        menu.add_widget(self.make_button("Age Calculator", self.open_AgeCalculator))
        menu.add_widget(self.make_button("Password Strength Checker", self.open_PasswordStrengthChecker))

        menu.add_widget(self.make_button("Counter", self.open_Counter))
        menu.add_widget(self.make_button("Calculator", self.open_Calculator))
        menu.add_widget(self.make_button("Surprise!", self.open_Surprise))

        self.root_screen.add_widget(menu)
#%% 
   
    def make_button(self, text, func):
        btn = Button(text=text, size_hint_y=None, height=60)
        btn.bind(on_press=func)
        return btn

   
    def show_screen(self, title):
        self.root_screen.clear_widgets()

        layout = BoxLayout(orientation="vertical", padding=20, spacing=20)
        layout.add_widget(Label(text=title, font_size=30))

        back = Button(text="Back to Menu", size_hint_y=None, height=60)
        back.bind(on_press=self.menu)
        layout.add_widget(back)

        self.root_screen.add_widget(layout)
        
        
    def back_button(self):
        btn = Button(text="Back", size_hint_y=None, height=60)
        btn.bind(on_press=self.menu)
        return btn


  
 
        
    
        
#%%
    def open_NumberGuessingGame(self, instance):
        
        self.root_screen.clear_widgets()
        self.score = 0

        box = BoxLayout(orientation="vertical", padding=20)
        i = TextInput(hint_text="Guess 1–10", multiline=False)
        out = Label(text="")
        self.score_label = Label(text="Score: 0")
        
        
        
        
        def update_color():        
            if self.score >= 10:
                
                i.background_color = (0.90, 0.90, 0.98, 1)
                
            elif self.score >=5 :
                
                i.background_color = (0.70, 0.20, 1.00, 1)
                
            if self.score == 0:
                
                i.background_color = (1,1,1,1)
                
            elif self.score <= -10:
                
                i.background_color = (0.86, 0.18, 0.18, 1)
                
            elif self.score <= -1:
                i.background_color = (0.98, 0.55, 0.55, 1)
       
        def check(x):
            
            
            try:
                g = int(i.text)
                
                
                if g <1:
                    
                    out.text = "Invalid input"
                else:     
                    n = random.randint(1,10)
                    
                    
                    if g == n:
                        out.text = "Correct!"
                        out.color = (0,1,0,1)
    
                        self.score += 1
                        update_color()
                        n = random.randint(1,10)
                    elif g<n:
                        
                            out.text = "Wrong! The number is bigger"
                            out.color = (1,0,0,1)
                            self.score -= 1
                            update_color()
                    else :
                            out.text = "Wrong! The number is smaller"
                            out.color = (1,0,0,1)
                            self.score -= 1
    
                    self.score_label.text = f"Score: {self.score}"
            
            except:
                out.text = "Invalid input"
                
                
        
                
            
            
            
        
        
        
        
        
        
        box.add_widget(i)
        box.add_widget(self.score_label)
        box.add_widget(Button(text="Check", on_press=check))
        box.add_widget(out)
        box.add_widget(self.back_button())

        
        self.root_screen.add_widget(box)



#%% 


    def open_RandomNumberGenerator(self, instance):
        
        
        self.root_screen.clear_widgets()

        layout = BoxLayout(orientation="vertical", padding=10, spacing=10)
        
        out = Label(text="")
        
        def check_number(instance):
            
            n = random.randint(1,100)
            out.text = str(n)
        
        
        
        
        
        btn = Button(text="Check")
        btn.bind(on_press=check_number)
        
        
        
            
            
        layout.add_widget(out)
        layout.add_widget(btn)
        
        
        
        
        
        layout.add_widget(self.back_button())

       
        
        
 
        self.root_screen.add_widget(layout)
        
        
#%%
    
        
#%% 
    def open_Note(self, instance):
        self.root_screen.clear_widgets()

        layout = BoxLayout(orientation="vertical", padding=10, spacing=10)

        note_input = TextInput(
        hint_text="Write your notes here...",
        multiline=True
    )
        layout.add_widget(note_input)

        layout.add_widget(self.back_button())


        self.root_screen.add_widget(layout)


    

#%% 
    def open_Checker(self, instance):
        
        self.root_screen.clear_widgets()

        layout = BoxLayout(orientation="vertical", padding=10, spacing=10)
        
        out = Label(text="")
        
        user_input = TextInput(hint_text="Enter a number here",
                               multiline=False)
        
        
        def check_number(instance):
            
            n = 0
            
            try: 
                n = int(user_input.text)
            
            except:
                
                out.text = "Invalid Input"
                return
                
            if n%2 == 0:
                
                out.text = "This number is even."
                user_input.background_color = (0.10, 0.80, 1.00, 1)
                
            else:
                
                out.text = "This number is odd."
                user_input.background_color = (0.54, 0.17, 0.89, 1)
            
            
        btn = Button(text="Check")
        btn.bind(on_press=check_number)
        
        
        
            
            
        layout.add_widget(user_input)
        layout.add_widget(out)
        layout.add_widget(btn)
        
        
        
        
        layout.add_widget(self.back_button())

       
        
        
 
        self.root_screen.add_widget(layout)
        
            
            
        
        
        
#%% 
    def open_MultiplicationTable(self, instance):
        
        self.root_screen.clear_widgets()

        layout = BoxLayout(orientation="vertical", padding=10, spacing=10)
        
        out = Label(text="")
        
        user_input = TextInput(hint_text="Enter a number here",
                               multiline=False)
        
        def generate_table(table):
            
            out.text = ""
            
            try :
                n = int(user_input.text)
        
                for i in range (1,11):
                    j = i*n
                    out.text += f" {n}*{i}={j}\n"
            except:
                out.text="Invalid Input"
                
                
        btn = Button(text="Generate")
        btn.bind(on_press=generate_table)

        layout.add_widget(user_input)
        layout.add_widget(btn)
        layout.add_widget(out)

        self.root_screen.add_widget(layout)
        
        
        layout.add_widget(self.back_button())

                
            
        
        
            
            
        
        
#%% 
    def open_AgeCalculator(self, instance):
        
        self.root_screen.clear_widgets()

        layout = BoxLayout(orientation="vertical", padding=10, spacing=10)
        
        out = Label(text="")
        
        user_input = TextInput(hint_text="Enter your birth year",
                               multiline=False)

        def calculate_age(instance):
            
            try:
                birth_year = int(user_input.text)
            except:
                out.text = "Invalid input"
                return
            current_year = datetime.now().year
            
            if birth_year<= current_year:
                
                age = current_year - birth_year
                out.text = f"You are {age} years old."
                
            else:
                
                out.text = "Your input is invalid."
            
           
                
                
                
                
        btn = Button(text= "Calculate")
        btn.bind(on_press=calculate_age)
            
        layout.add_widget(user_input)
        layout.add_widget(btn)
        layout.add_widget(out)
            
            
        
            
        layout.add_widget(self.back_button())

        
            

        self.root_screen.add_widget(layout)
        
        
        
       
#%% 
    def open_PasswordStrengthChecker(self, instance):
        
        self.root_screen.clear_widgets()

        layout = BoxLayout(orientation="vertical", padding=10, spacing=10)
        
        out = Label(text="")
        
        password = TextInput(hint_text="Enter a password here",
                               multiline=False, password=True)
        
        
        def check_password(instance):
            
            
            pw = password.text
            
        
            score = 0
            
            if len(pw) > 8:
                score += 1
                
            if any(p.islower() for p in pw):
                score += 1
                
            if any(p.isupper() for p in pw):
                score += 1
                
            if any(p.isdigit() for p in pw):
                score += 1
                
            if any(p in "?,!@#$%^&*()-/+=.<>;:" for p in pw):
                score += 1
                
                
            if score == 5:
                
                out.text = "This password is really strong."
                password.background_color = (0.36, 0.80, 0.55, 1)
                
            elif score>= 3:
                
                out.text = "This password is ok, but not strong."
                password.background_color = (1.00, 0.68, 0.35, 1)
                
            else:
                out.text = "This password is weak."
                password.background_color = (0.96, 0.36, 0.48, 1)
                
            
        
        btn3 = Button(text="Check")
        btn3.bind(on_press=check_password)

        layout.add_widget(password)
        layout.add_widget(btn3)
        layout.add_widget(out)
        
        
        
        
        layout.add_widget(self.back_button())

    
       
        
        
 
        self.root_screen.add_widget(layout)
        
        
        
        


   

   
#%% 
    def open_Counter(self, instance):
        
        self.root_screen.clear_widgets()

        layout = BoxLayout(orientation="vertical", padding=10, spacing=10)
        n = 0
        out = Label(text=str(n), font_size=40)
        
        
        
        
        def add(number):
            nonlocal n
            n +=1
            out.text = str(n)
            
        def subtract(number):
            nonlocal n
            n -=1
            out.text = str(n)
            
            
        keyboard = BoxLayout(orientation="horizontal", padding=10, spacing=10)
        
        btn1 = Button(text="+", font_size=40)
        btn2 = Button(text="-", font_size=40)
        btn1.bind(on_press=add)
        btn2.bind(on_press=subtract)
        keyboard.add_widget(btn1)
        keyboard.add_widget(btn2)
        
        layout.add_widget(out)
        layout.add_widget(keyboard)
        
        
        
        layout.add_widget(self.back_button())

        
        self.root_screen.add_widget(layout)
        
        
        

        
            
            
            
            
        
        
        
#%% 
    def open_Calculator(self, instance):
    
        self.root_screen.clear_widgets()
    
        operators = ["/", "*", "+", "-", "."]
        last_was_operator = False
    
        layout = BoxLayout(orientation="vertical", padding=10, spacing=10)
    
        solution = TextInput(
            multiline=False,
            readonly=True,
            halign="right",
            font_size=55
        )
        layout.add_widget(solution)
    
        def on_button_press(btn):
            nonlocal last_was_operator
            text = btn.text
            current = solution.text
    
            if text == "C":
                solution.text = ""
                last_was_operator = False
                return
    
            if text == "Delete":
                solution.text = current[:-1]
                return
    
            if last_was_operator and text in operators:
                return
    
            if current == "" and text in operators:
                return
    
            solution.text += text
            last_was_operator = text in operators
    
        def on_solution(btn):
            try:
                solution.text = str(eval(solution.text))
            except:
                solution.text = "Error"
    
        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            [".", "0", "C", "+"]
        ]
    
        for row in buttons:
            h_layout = BoxLayout()
            for label in row:
                b = Button(text=label)
                b.bind(on_press=on_button_press)
                h_layout.add_widget(b)
            layout.add_widget(h_layout)
    
        delete_btn = Button(text="Delete")
        delete_btn.bind(on_press=on_button_press)
        layout.add_widget(delete_btn)
    
        equals_btn = Button(text="=")
        equals_btn.bind(on_press=on_solution)
        layout.add_widget(equals_btn)
    
    
        layout.add_widget(self.back_button())

        
        
    
        self.root_screen.add_widget(layout)
        
 #%%       
    def open_Surprise(self, instance):
        
        
        self.root_screen.clear_widgets()

        layout = BoxLayout(orientation="vertical", padding=10, spacing=10)
        
        out = Label(text ="Merry Christmass and Happy New Year. I love you!")
        
        layout.add_widget(out)
        
        layout.add_widget(self.back_button())

        
        
    
        self.root_screen.add_widget(layout)


#%%
MyApp().run()
