import webbrowser, sys, pyperclip


# open the page on browser
# webbrowser.open('https://inventwithpython.com/')

args = sys.argv

print(args)
# ['.\\001-02-webbrowser-mapit.py', 'Av', 'Mal', 'Hermes', 'da', 'Fonseca', '286', 'Bessa']
address = ''
if len(args) > 1:
    address = ''.join(args[1:])
    print(address)
else:
    address = pyperclip.paste()
    print(address)

opened = webbrowser.open('https://www.google.com/maps/place/' + address)

tambau = 'Rua Tambau 345 Ramos RJ'
webbrowser.open('https://www.google.com/maps/place/' + tambau)