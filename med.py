import tkinter as tk
from tkinter import messagebox
import numpy as np

# Importations pour Matplotlib
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk

# --- Constantes pour le calcul ---
NUM_POINTS = 100 # Nombre de points pour calculer le profil E(z)

# Variables globales pour le graphique
fig = None
ax = None
canvas_widget = None
toolbar_widget = None

def calculate_youngs_modulus_profile():
    global fig, ax, canvas_widget, toolbar_widget # Déclarer comme globales pour les manipuler

    try:
        # 1. Récupération des entrées
        h = float(entry_thickness.get())
        Ec = float(entry_Ec.get())
        Em = float(entry_Em.get())
        k = float(entry_k.get())
        
        # 2. Vérifications
        if h <= 0 or k < 0:
            messagebox.showerror("Erreur", "L'épaisseur (h) doit être positive et l'indice de gradient (k) non-négatif.")
            return

        # 3. Calcul du profil E(z)
        
        # Vecteur d'épaisseur z allant de -h/2 à +h/2
        z = np.linspace(-h / 2, h / 2, NUM_POINTS)
        
        # L'argument de puissance : (z + h/2) / h
        power_arg = (z + h / 2) / h 
        
        # Calcul de E(z) = Ec + (Em - Ec) * ((z + h/2) / h)^k
        E_z = Ec + (Em - Ec) * (power_arg**k)
        
        # 4. Identification des valeurs clés (min, max, milieu)
        
        E_min = np.min(E_z)
        E_max = np.max(E_z)
        E_mid_index = np.abs(z - 0).argmin() # Trouver l'index le plus proche de z=0
        E_mid = E_z[E_mid_index]
        
        # 5. Affichage des résultats textuels
        
        result_text = f"**Paramètres FGM**\n"
        result_text += f"Module Céramique (Ec): {Ec:,.2e} Pa\n"
        result_text += f"Module Métal (Em): {Em:,.2e} Pa\n"
        result_text += f"Épaisseur (h): {h:.4f} m\n"
        result_text += f"Indice de Gradient (k): {k:.2f}\n"
        result_text += "---"
        
        result_text += "\n**Profil E(z) (Points Clés)**\n"
        result_text += f"Module minimum (à z = -h/2) : {E_min:,.2e} Pa\n"
        result_text += f"Module maximum (à z = +h/2) : {E_max:,.2e} Pa\n"
        result_text += f"Module au plan neutre (à z = 0) : {E_mid:,.2e} Pa\n"
        
        result_label.config(text=result_text, justify=tk.LEFT, font=('Courier', 10, 'bold'))

        # 6. Mise à jour ou création du graphique
        if fig is None: # Créer le graphique la première fois
            fig, ax = plt.subplots(figsize=(6, 4)) 
            
            # Intégrer le graphique dans Tkinter
            canvas = FigureCanvasTkAgg(fig, master=graph_frame)
            canvas_widget = canvas.get_tk_widget()
            canvas_widget.pack(side=tk.TOP, fill=tk.BOTH, expand=1)

            # Ajouter la barre d'outils (CORRECTION APPLIQUÉE ICI)
            toolbar = NavigationToolbar2Tk(canvas, graph_frame)
            toolbar.update()
            # On utilise l'objet 'toolbar' lui-même comme widget Tkinter
            toolbar_widget = toolbar 
            toolbar_widget.pack(side=tk.BOTTOM, fill=tk.X)
            
        # Effacer le graphique précédent et tracer le nouveau
        ax.clear()
            
        # Effacer le graphique précédent et tracer le nouveau
        ax.clear()
        ax.plot(z, E_z, label="E(z) profile", color='blue')
        ax.set_title("Profil du Module d'Young E(z) en fonction de z")
        ax.set_xlabel("Position en épaisseur z (m)")
        ax.set_ylabel("Module d'Young E(z) (Pa)")
        ax.grid(True)
        ax.legend()
        
        # Marquer les points clés sur le graphique
        ax.plot([-h/2, h/2, 0], [E_min, E_max, E_mid], 'ro', markersize=6) # Points rouges pour min, max, mid
        
        fig.canvas.draw_idle() # Redessiner le canvas

    except ValueError:
        messagebox.showerror("Erreur", "Veuillez entrer des valeurs numériques valides dans tous les champs.")
    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur inattendue est survenue : {e}")

# --- Interface Tkinter ---
root = tk.Tk()
root.title("Calculateur et Visualiseur de Module d'Young FGM E(z)")

# --- Cadre pour les entrées ---
input_frame = tk.Frame(root, padx=10, pady=10)
input_frame.pack(side=tk.TOP, fill=tk.X)

tk.Label(input_frame, text="Épaisseur (h, m):").pack(pady=2)
entry_thickness = tk.Entry(input_frame)
entry_thickness.pack()

tk.Label(input_frame, text="Module d'Young Céramique (Ec, Pa):").pack(pady=2)
entry_Ec = tk.Entry(input_frame)
entry_Ec.pack()

tk.Label(input_frame, text="Module d'Young Métal (Em, Pa):").pack(pady=2)
entry_Em = tk.Entry(input_frame)
entry_Em.pack()

tk.Label(input_frame, text="Indice de Gradient (k):").pack(pady=2)
entry_k = tk.Entry(input_frame)
entry_k.pack()

tk.Button(input_frame, text="Calculer et Afficher E(z)", command=calculate_youngs_modulus_profile).pack(pady=10)

# --- Cadre pour les résultats textuels ---
result_frame = tk.Frame(root, padx=10, pady=5)
result_frame.pack(side=tk.TOP, fill=tk.X)
result_label = tk.Label(result_frame, text="", relief="sunken", borderwidth=1, padx=5, pady=5)
result_label.pack(padx=10, pady=5, fill='x')

# --- Cadre pour le graphique ---
graph_frame = tk.Frame(root, padx=10, pady=5)
graph_frame.pack(side=tk.BOTTOM, fill=tk.BOTH, expand=1) # Remplir l'espace restant

# Initialiser le graphique vide au démarrage si nécessaire,
# ou le créer seulement après le premier calcul.
# Pour l'instant, on le crée dynamiquement.

root.mainloop()
