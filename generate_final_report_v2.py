from docx import Document
from docx.shared import Pt
import os

def clean_document_after_cover(doc):
    """
    Removes all content after the cover page.
    Assumes the cover page ends around the paragraph containing "Matricules".
    """
    cutoff_paragraph = None
    cutoff_index = -1
    
    for i, p in enumerate(doc.paragraphs):
        if "Matricules" in p.text or "Matricule" in p.text:
            cutoff_paragraph = p
            cutoff_index = i
            break
    
    if cutoff_index == -1:
        print("Warning: 'Matricules' keyword not found. Appending to end of document.")
        return

    print(f"Found cutoff at paragraph {cutoff_index}: {cutoff_paragraph.text}")

    # Strategy: Locate the xml element of the cutoff paragraph in the document body
    # and remove all following siblings.
    
    body = doc.element.body
    
    # We need to find the child element corresponding to the cutoff paragraph
    # doc.paragraphs[i] wraps a <w:p> element.
    cutoff_element = cutoff_paragraph._element
    
    # Iterate through body children and identify which ones are after the cutoff
    found = False
    elements_to_remove = []
    
    for child in body:
        if found:
            elements_to_remove.append(child)
        if child == cutoff_element:
            found = True
            
    print(f"Removing {len(elements_to_remove)} elements after cover page.")
    for element in elements_to_remove:
        body.remove(element)

def add_image_placeholder(doc, title):
    doc.add_paragraph()
    p = doc.add_paragraph(f"[INSÉRER IMAGE ICI : {title}]")
    p.alignment = 1 # Center
    run = p.runs[0]
    run.italic = True
    run.font.color.rgb = None 
    doc.add_paragraph()

def generate_report():
    base_path = "g:\\3D_Objects\\Python_Works\\TPE INF 355 - FunQuizz"
    source_path = os.path.join(base_path, "TPE INF 355 - GROUPE 27 - FunQuizz.docx")
    output_path = os.path.join(base_path, "Rapport_Final_FunQuizz.docx")
    
    if not os.path.exists(source_path):
        print(f"Error: Source file not found at {source_path}")
        return

    doc = Document(source_path)
    
    # 1. Clean old content
    clean_document_after_cover(doc)
    
    # 2. Add Content
    doc.add_page_break()
    
    # Try adding title with fallback
    try:
        title = doc.add_heading('Rapport de Projet : FunQuizz', 0)
    except KeyError:
        # Fallback if 'Title' style is missing
        title = doc.add_paragraph('Rapport de Projet : FunQuizz')
        title.style = 'Normal'
        run = title.runs[0]
        run.bold = True
        run.font.size = Pt(24)
        
    title.alignment = 1 # Center
    
    doc.add_heading('Table des Matières', level=1)
    doc.add_paragraph('1. Introduction')
    doc.add_paragraph('2. Présentation du Sujet')
    doc.add_paragraph('3. Architecture Technique')
    doc.add_paragraph('4. Fonctionnalités et Parcours Utilisateur')
    doc.add_paragraph('5. Conclusion')
    doc.add_page_break()

    # Introduction
    doc.add_heading('1. Introduction', level=1)
    doc.add_paragraph('Dans un contexte où le smartphone est un outil d\'apprentissage clé, nous avons conçu "FunQuizz", une application de culture générale (Projet 3). Pour répondre aux défis de fluidité et de maintenance, nous avons choisi l\'architecture MVVM et Jetpack Compose. Ce rapport détaille notre approche technique pour bâtir une application robuste débutant par la MainActivity.')

    # Présentation du Sujet
    doc.add_heading('2. Présentation du Sujet', level=1)
    doc.add_paragraph('L\'objectif du projet (Projet 3 - INF355) était de réaliser une application de Quiz testant les connaissances de l\'utilisateur.')
    doc.add_paragraph('Les exigences principales comprenaient :')
    p = doc.add_paragraph('• ')
    p.add_run('La gestion complexe de la navigation entre les écrans.')
    p = doc.add_paragraph('• ')
    p.add_run('La persistance et la gestion des états (scores, réponse sélectionnée).')
    p = doc.add_paragraph('• ')
    p.add_run('L\'utilisation d\'une architecture logicielle robuste.')

    add_image_placeholder(doc, "Maquette Globale ou Diagramme de Cas d'Utilisation")

    # Architecture
    doc.add_heading('3. Architecture Technique', level=1)
    doc.add_paragraph('Nous avons opté pour une stack technologique moderne recommandée par Google pour assurer performance et évolutivité.')

    doc.add_heading('3.1 Choix Technologiques', level=2)
    p = doc.add_paragraph('• Langage : ')
    p.add_run('Kotlin').bold = True
    p.add_run(', pour sa concision et sa sécurité.')
    
    p = doc.add_paragraph('• UI Toolkit : ')
    p.add_run('Jetpack Compose').bold = True
    p.add_run(', pour des interfaces déclaratives dynamiques.')

    doc.add_heading('3.2 Pattern MVVM (Model-View-ViewModel)', level=2)
    doc.add_paragraph('L\'architecture MVVM sépare la logique métier de l\'interface. Le ViewModel expose des flux de données observés par la Vue, assurant une mise à jour automatique de l\'interface.')
    
    add_image_placeholder(doc, "Schéma de l'architecture MVVM")

    doc.add_heading('3.3 Structure du Projet (src)', level=2)
    doc.add_paragraph('Le code est modulaire :')

    bullet = doc.add_paragraph('• ')
    run = bullet.add_run('com.ever.funquizz.model')
    run.bold = True
    bullet.add_run(' : Entités de données (Question, Category...).')

    bullet = doc.add_paragraph('• ')
    run = bullet.add_run('com.ever.funquizz.repository')
    run.bold = True
    bullet.add_run(' : Accès aux données.')

    bullet = doc.add_paragraph('• ')
    run = bullet.add_run('com.ever.funquizz.viewmodel')
    run.bold = True
    bullet.add_run(' : Logique métier et gestion d\'état.')

    bullet = doc.add_paragraph('• ')
    run = bullet.add_run('com.ever.funquizz.ui')
    run.bold = True
    bullet.add_run(' : Activités et composants graphiques.')
    
    # Fonctionnalités
    doc.add_heading('4. Fonctionnalités et Parcours Utilisateur', level=1)
    
    doc.add_heading('4.1 Démarrage et Configuration', level=2)
    doc.add_paragraph('L\'application démarre sur la MainActivity qui lance StartActivity. L\'utilisateur configure ensuite sa partie via CategoryActivity et LevelActivity.')
    add_image_placeholder(doc, "Écrans d'Accueil et de Sélection (StartActivity, CategoryActivity)")

    doc.add_heading('4.2 Le Jeu (Quiz)', level=2)
    doc.add_paragraph('QuestionActivity orchestre le quiz. L\'interface réactive affiche la progression et valide les réponses instantanément.')
    add_image_placeholder(doc, "Écran du Quiz (QuestionActivity)")

    doc.add_heading('4.3 Résultats', level=2)
    doc.add_paragraph('ScoreActivity affiche le bilan final tandis que BestScoreActivity permet de consulter l\'historique des performances.')
    add_image_placeholder(doc, "Écran des Scores (ScoreActivity)")

    # Conclusion
    doc.add_heading('5. Conclusion', level=1)
    doc.add_paragraph('FunQuizz illustre la puissance du couple MVVM et Jetpack Compose pour créer des applications Android performantes. Cette architecture a résolu nos problèmes de gestion d\'état tout en offrant une base saine pour de futures évolutions, comme le multijoueur ou le portage iOS via Kotlin Multiplatform.')

    doc.save(output_path)
    print(f"Rapport généré avec succès : {output_path}")

if __name__ == "__main__":
    generate_report()
