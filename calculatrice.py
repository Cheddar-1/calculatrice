import tkinter as tk

compteur = []
liste = []

root = tk.Tk()

l1 = tk.Label(root, text="<--calculatrice-->")
l2 = tk.Label(root, text="") 
texte_actuel = l2.cget("text")
l1.grid(row=0, column=0, columnspan=4)
l2.grid(row=1, column=0, columnspan=4)


def action_clic(e):
    global compteur
    x = "+"
    compteur.append(x)
    liste.append(x)
    texte_actuel1 = l2.cget("text")
    l2.config(text=texte_actuel1 + x)

def action_clic1(e):
    global compteur
    y = "1"
    m = 1
    compteur.append(m)
    liste.append(y)
    texte_actuel2 = l2.cget("text")
    l2.config(text=texte_actuel2 + y)

def action_clic2(e):
    global compteur
    def nombre(tab):
        nom = 0
        ele = 0
        xm = []
        v = 0
        for element in tab:
            if element in ["+","*","//", "-"]:
                while nom != 0:
                    xm.append(tab[ele - nom] * (10 ** (nom - 1)))
                    nom -= 1
                if element == 0:
                    pass
                else :
                    xm.append(element)
                nom = 0
            else:
                nom += 1
            ele += 1
        while nom != 0:
            v = tab[ele - nom] * (10 ** (nom - 1))
            if v == 0:
                pass
            else:
                xm.append(v)
            nom -= 1
        return xm

    def somme_liste(liste):
        total = 0
        operation = "+"
        print(liste)
        for element in liste:
            if element in ["+", "-", "*", "//"]:
                operation = element
            elif isinstance(element,str):
              pass
            else:
                if operation == "+":
                    total = total + element
                elif operation == "-":
                    total = total - element
                elif operation == "*":
                    total = total * element
                elif operation == "//":
                    total = total // element

        return total
    print(compteur)
    resultat = nombre(compteur)
    fin = somme_liste(resultat)
    l2.config(text=str(fin))
    compteur = [fin]

def action_clic3(e):
    global compteur
    x = "-"
    compteur.append(x)
    liste.append(x)
    texte_actuel1 = l2.cget("text")
    l2.config(text=texte_actuel1 + x)

def action_clic4(e):
    global compteur
    compteur = []
    l2.config(text="")
def action_clic5(e):
    global compteur
    x = "*"
    compteur.append(x)
    liste.append(x)
    texte_actuel1 = l2.cget("text")
    l2.config(text=texte_actuel1 + x)
def action_clic6(e):
    global compteur
    x = "//"
    compteur.append(x)
    liste.append(x)
    texte_actuel1 = l2.cget("text")
    l2.config(text=texte_actuel1 + x)


def action_clic_number(num):
    def handler(e):
        global compteur
        compteur.append(int(num))
        texte_actuel = l2.cget("text")
        l2.config(text=texte_actuel + num)
    return handler

# Boutons
buttons = [
    ("7", 2, 0), ("8", 2, 1), ("9", 2, 2), ("+", 2, 3),
    ("4", 3, 0), ("5", 3, 1), ("6", 3, 2), ("-", 3, 3),
    ("1", 4, 0), ("2", 4, 1), ("3", 4, 2), ("=", 4, 3),
    ("C", 5, 0), ("0", 5, 1),("*", 5, 2),("//", 5, 3),
]

for (text, row, col) in buttons:
    btn = tk.Button(root, text=text)
    if text == "+":
        btn.bind("<Button-1>", action_clic)
    elif text == "-":
        btn.bind("<Button-1>", action_clic3)
    elif text == "=":
        btn.bind("<Button-1>", action_clic2)
    elif text == "C":
        btn.bind("<Button-1>", action_clic4)
    elif text == "*":
        btn.bind("<Button-1>", action_clic5)
    elif text == "//":
        btn.bind("<Button-1>", action_clic6)
    else:
        btn.bind("<Button-1>", action_clic_number(text))
    btn.grid(row=row, column=col, padx=5, pady=5)

root.mainloop()
