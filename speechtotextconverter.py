from tkinter import*
import speech_recognition as sr
from tkinter import messagebox
from tkinter.filedialog import asksaveasfile

window = Tk()
window.title('Speech to Text')
window.geometry('800x600')

def translate():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print('Speak anything')
        audio = r.listen(source)
        try:
            text = r.recognize_google(audio)
        except sr.UnknownValueError:
            text = 'Sorry, could not understand your voice'
        except sr.RequestError:
            text = 'Could not request result'
        t1.delete(1.0, END)
        t1.insert(END, text)

def save():
    fout = asksaveasfile(defaultextension = 'txt', filetypes=[('Text Files', '*.txt'), ('All Files', '*.*')])
    if fout:
        fout.write(t1.get(1.0, END).strip())
        fout.close()
        messagebox.showinfo('Success', 'Text saved successfully')
    else:
        messagebox.showwarning('Warning', 'Text not saved')

l1 = Label(window, text = 'Voice Notepad', font = ('Arial', 30, 'bold'))
l1.grid(row = 0, column = 0,padx = 20, pady = 20)

l2 = Label(window, text = 'Click button to start recording speech')
l2.grid(row = 1, column = 0, padx = 10, pady = 20)

t1 = Text(window, height = 15, width = 80)
t1.grid(row = 2, column = 0, padx = 20, pady = 20, columnspan = 2)

b1 = Button(window, text = 'Save the text', width = 20, command=save)
b1.grid(row = 3, column = 0, pady = 10)

b2 = Button(window, text = 'Click to record', font = ('Arial', 20, 'bold'), width = 15, command=translate)
b2.grid(row = 3, column = 1, padx = 20, pady = 20)


window.mainloop()