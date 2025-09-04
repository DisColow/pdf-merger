import sys
import os
import tkinter as tk
from tkinter import simpledialog, messagebox
from PyPDF2 import PdfMerger

def demander_nom_fichier():
    """Ouvre une fenêtre graphique pour demander le nom du fichier final"""
    root = tk.Tk()
    root.withdraw()  # Cacher la fenêtre principale
    nom = simpledialog.askstring("Nom du fichier", "Entrez le nom du fichier PDF final :", parent=root)
    root.destroy()
    return nom

def fusionner_pdfs(pdf_paths):
    try:
        if len(pdf_paths) < 2:
            messagebox.showwarning("Attention", "Glissez au moins deux fichiers PDF sur le script.")
            return

        # Dossier de sortie = dossier où se trouve le script
        dossier_sortie = os.path.dirname(os.path.abspath(__file__))

        # Demander le nom du fichier de sortie via une fenêtre graphique
        output_name = demander_nom_fichier()
        if not output_name:
            messagebox.showinfo("Annulé", "Aucun nom de fichier fourni. Opération annulée.")
            return

        # Ajouter l'extension .pdf si manquante
        if not output_name.lower().endswith(".pdf"):
            output_name += ".pdf"

        # Chemin complet du fichier final
        output_path = os.path.join(dossier_sortie, output_name)

        # Créer un objet PdfMerger
        merger = PdfMerger()

        # Ajouter tous les fichiers PDF dans l'ordre donné
        for pdf in pdf_paths:
            merger.append(pdf)

        # Écrire le PDF final
        merger.write(output_path)
        merger.close()

        messagebox.showinfo("Succès", f"Fichier fusionné enregistré :\n{output_path}")

    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur est survenue :\n{e}")

if __name__ == "__main__":
    # Récupère les fichiers glissés sur le script
    pdf_files = sys.argv[1:]
    # Supprime les guillemets autour des chemins Windows
    pdf_files = [f.strip('"') for f in pdf_files]
    # Lancer la fusion
    fusionner_pdfs(pdf_files)
