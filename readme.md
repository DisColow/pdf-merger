# 📝 Fusionneur de PDF (Drag & Drop)

Un petit utilitaire Python qui permet de **fusionner plusieurs fichiers PDF** en les **glissant-déposant** directement sur le script.  
Une **fenêtre graphique** s’ouvre pour demander le **nom du fichier final**, puis le PDF fusionné est enregistré **au même endroit que le script**.

---

## ⚙️ Fonctionnalités

- 🖱️ **Glisser-déposer** vos fichiers PDF sur le script
- 🪟 Fenêtre graphique pour demander le **nom du fichier final**
- 📂 Le PDF fusionné est enregistré **dans le dossier du script**
- ✅ Aucun ordre imposé : les fichiers sont fusionnés dans l’ordre du glisser-déposer

---

## 🛠️ Installation

1. **Installer Python**  
   Téléchargez et installez [Python](https://www.python.org/downloads/) si ce n’est pas déjà fait.

2. **Installer la bibliothèque requise**  
   Ouvrez un terminal (**CMD** ou **PowerShell**) et lancez :

    ```bash
    pip install PyPDF2
    ```

3. Téléchargez le fichier [`fusion_pdf_gui.py`](fusion_pdf_gui.py) et placez-le dans le dossier où vous souhaitez enregistrer les fichiers fusionnés.

---

## 🚀 Utilisation

### **1. Glisser-déposer des PDF sur le script**

* Sélectionnez **au moins deux fichiers PDF**.
* Glissez-déposez-les sur le fichier `fusion_pdf_gui.py`.
* Une **fenêtre graphique** s'ouvre pour vous demander le **nom du fichier final**.
* Le fichier fusionné est créé **dans le même dossier que le script**.

---

## 💡 Conseils

* Si **rien ne se passe** quand vous glissez-déposez vos PDF :

  * Assurez-vous que **Python est installé**.
  * Assurez-vous que les fichiers `.py` sont bien associés à **Python** :

    * Clic droit → **Ouvrir avec** → **Choisir une autre application** → Sélectionnez **Python** → Cochez **Toujours utiliser cette application**.
* Si vous préférez un **exécutable `.exe` autonome** (sans installer Python), vous pouvez le créer avec **PyInstaller** :

  ```bash
  pip install pyinstaller
  pyinstaller --onefile --noconsole fusion_pdf_gui.py
  ```

  L’exécutable sera généré dans le dossier `dist/`.

---

## 📂 Exemple

Si vous glissez `doc1.pdf`, `doc2.pdf`, `doc3.pdf` sur le script,
et que vous entrez **"Rapport\_Final"** comme nom :

* Fichier généré :

  ```
  Rapport_Final.pdf
  ```
* Emplacement :

  ```
  [Dossier_du_script]/Rapport_Final.pdf
  ```

---

## 🧩 Dépendances

* [Python 3.8+](https://www.python.org/)
* [PyPDF2](https://pypi.org/project/PyPDF2/)

---

## 📜 Licence

Ce projet est sous licence **MIT** — utilisation libre et gratuite.
