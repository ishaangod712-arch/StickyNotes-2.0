import sys 
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
#First import the library called PySide6
from PySide6.QtWidgets import (
    QApplication,
    QTextEdit,
    QVBoxLayout,
    QWidget,
    QHBoxLayout,
    QPushButton,
    QSystemTrayIcon
)
#This is an instance of QApplication, all these widgets are inherited from the PySide6 library.
app = QApplication(sys.argv)
#This store represents the note window objects in this program and it's keyed by the id. 
active_note_windows = {}

class NoteWindow(QWidget): 
    #We defined this simple class by sub-defining QWidget. It's a subclass of QWidget
    def __init__(self):
        super().__init__()
        self.setWindowFlags(self.windowFlags()|Qt.WindowType.FramelessWindowHint|Qt.WindowType.WindowStaysOnTopHint) 
        # This part sets the parameters for the window, in this case making it frame-less.
        self.setStyleSheet("background: #FFFF99; color: #62622f; border: 0; font-size: 16pt;")
        #This part customizes the sheet, by adding parameters, like background color, border, font size, etc. personalizing it.
        layout = QVBoxLayout() 
        #This leads to a vertical layout for the text in the notes.
        buttons = QHBoxLayout()
        #This sets the parameters of the buttons for the box layout, defines the buttons variable that will be used forward.
        self.close_btn = QPushButton("x")
        #This creates the text on the button that will close the window.
        self.close_btn.setStyleSheet("font-weight: bold; font-size: 25px; width: 25px; height: 25px;")
        #This sets the parameters for the close button and its dimensions, like font, width and height.
        self.close_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        #This sets the shape of the cursor, in this case, the pointing hand cursor.
        self.close_btn.clicked.connect(self.close)
        #This runs the program for what happens when the button with the x is clicked. It closes the window.
        buttons.addStretch()
        #It adds a stretching effect on the left and right of the push button. Pushes button to the right side of the screen.
        buttons.addWidget(self.close_btn)
        #Creates the widget for the close button
        layout.addLayout(buttons)
        #Sets parameters and layout for the buttons
        self.text = QTextEdit()
        #Allows for text to be edited on the note
        layout.addWidget(self.text)
        #Allows for widgets to be added for the text
        self.setLayout(layout)
        #Finalizes the layout of the window.
        active_note_windows[id(self)] = self
        #Causes it to store a reference to this note in the active note windows.
    
    def mousePressEvent(self,e):
        #We defined this function as the first of three steps, what happens when the mouse is pressed.
        self.previous_pos = e.globalPosition()
        #Accounts for the previous position of the mouse
    
    def mouseMoveEvent(self,e):
        #This function was called for the second step, when the cursor is being moved.
        delta = e.globalPosition() - self.previous_pos
        #This takes the difference between the current and previous position, allowing for the program to see how much the cursor moved.
        self.move(self.x()+ delta.x(), self.y() + delta.y())
        #Delta is represented as the difference between these difference
        self.previous_pos = e.globalPosition()
        #Saves the new position, the old position was where it was, in reference to global position.

def createNoteWindow():
    note = NoteWindow()
    note.show()
    

createNoteWindow()

#This will create the System Tray Icon
icon = QIcon("Sticky-Note.png") 
icon.setIsMask(True)

#We are creating the tray here and making it visible.
tray = QSystemTrayIcon()
tray.setIcon(icon)
tray.setVisible(True)


def handleTrayClick(reason):
#If the tray is left clicked, then create a new note.
    if QSystemTrayIcon.ActivationReason(reason) == QSystemTrayIcon.ActivationReason.Trigger:
        createNoteWindow()

tray.activated.connect(handleTrayClick)


app.exec()
