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
    doc.add_paragraph('L\'évolution rapide des technologies mobiles a transformé nos méthodes d\'apprentissage et de divertissement. Les smartphones sont devenus des outils pédagogiques incontournables, permettant d\'accéder à la connaissance de manière ludique et interactive.')
    doc.add_paragraph('Dans ce contexte, les applications de type "Quiz" occupent une place privilégiée. Elles permettent non seulement de vérifier les acquis, mais aussi de stimuler la curiosité intellectuelle à travers des mécanismes de jeu stimulants (scores, niveaux, chronomètres).')
    
    doc.add_paragraph('Cependant, le développement d\'une telle application sur Android soulève plusieurs défis techniques. Comment concevoir une interface utilisateur fluide et réactive ? Comment gérer efficacement l\'état de l\'application (score, progression) tout en assurant une maintenance aisée du code ?')
    doc.add_paragraph('C\'est pour répondre à cette problématique que nous avons conçu "FunQuizz", une application de culture générale moderne. Ce rapport détaille notre démarche de développement, de l\'architecture MVVM mise en place jusqu\'à l\'implémentation des fonctionnalités clés avec Jetpack Compose.')

    # Présentation du Sujet
    doc.add_heading('2. Présentation du Sujet', level=1)
    doc.add_paragraph('Le projet s\'inscrit dans le cadre de l\'Unité d\'Enseignement INF355. L\'objectif (Projet 3) consistait à développer une application Android testant les connaissances de l\'utilisateur sur divers sujets.')
    doc.add_paragraph('Les exigences principales comprenaient :')
    p = doc.add_paragraph('• ')
    p.add_run('La gestion complexe de la navigation entre les écrans.')
    p = doc.add_paragraph('• ')
    p.add_run('La persistance et la gestion des états (scores, réponse sélectionnée).')
    p = doc.add_paragraph('• ')
    p.add_run('L\'utilisation d\'une architecture logicielle robuste.')

    # Architecture
    doc.add_heading('3. Architecture Technique', level=1)
    doc.add_paragraph('Pour garantir performance et maintenabilité, nous avons opté pour une stack technologique moderne recommandée par Google.')

    doc.add_heading('3.1 Choix Technologiques', level=2)
    p = doc.add_paragraph('• Langage : ')
    p.add_run('Kotlin').bold = True
    p.add_run(', pour sa concision et sa sécurité (null-safety).')
    
    p = doc.add_paragraph('• UI Toolkit : ')
    p.add_run('Jetpack Compose').bold = True
    p.add_run(', permettant de créer des interfaces déclaratives dynamiques.')

    doc.add_heading('3.2 Pattern MVVM (Model-View-ViewModel)', level=2)
    doc.add_paragraph('L\'architecture MVVM sépare la logique métier de l\'interface graphique :')
    doc.add_paragraph('Le ViewModel expose des flux de données (StateFlow) que la Vue observe. Cela permet à l\'interface de se mettre à jour automatiquement lors des changements d\'état (ex: passage à la question suivante).')

    doc.add_heading('3.3 Structure du Projet', level=2)
    doc.add_paragraph('Le code source est organisé de manière modulaire :')

    bullet = doc.add_paragraph('• ')
    run = bullet.add_run('com.ever.funquizz.model')
    run.bold = True
    bullet.add_run(' : Contient les classes de données (Data Classes) comme `Question`, `Category`, `Level`, et `Party` qui définissent la structure de nos objets.')

    bullet = doc.add_paragraph('• ')
    run = bullet.add_run('com.ever.funquizz.repository')
    run.bold = True
    bullet.add_run(' : Gère l\'accès aux données. Les repositories (`QuestionRepository`, `CategoryRepository`) simulent ou récupèrent les données pour les fournir aux ViewModels.')

    bullet = doc.add_paragraph('• ')
    run = bullet.add_run('com.ever.funquizz.viewmodel')
    run.bold = True
    bullet.add_run(' : Contient la logique métier. Par exemple, `QuestionViewModel` gère la validation des réponses et le calcul du score.')

    bullet = doc.add_paragraph('• ')
    run = bullet.add_run('com.ever.funquizz.ui')
    run.bold = True
    bullet.add_run(' : Contient les écrans et composants graphiques.')
    
    # Fonctionnalités
    doc.add_heading('4. Fonctionnalités et Parcours Utilisateur', level=1)
    doc.add_paragraph('L\'expérience utilisateur a été pensée pour être intuitive et progressive.')
    
    doc.add_heading('4.1 Point d\'Entrée', level=2)
    doc.add_paragraph('Le point d\'entrée de l\'application est la ')
    run = doc.add_paragraph().add_run('MainActivity')
    run.bold = True
    doc.add_paragraph('Elle initialise le thème, configure la navigation et lance l\'écran d\'accueil.')

    doc.add_heading('4.2 Déroulement d\'une Partie', level=2)
    doc.add_paragraph('1. **Démarrage** : L\'utilisateur est accueilli sur `StartActivity` avec une interface soignée.')
    doc.add_paragraph('2. **Configuration** : Il choisit une catégorie (`CategoryActivity`) puis un niveau de difficulté (`LevelActivity`), ce qui permet d\'adapter le quiz à ses préférences.')
    doc.add_paragraph('3. **Le Jeu** : `QuestionActivity` affiche les questions une par une. L\'utilisateur sélectionne une réponse via des composants personnalisés (`RoundedButton`). Une barre de progression ou un indicateur visuel (géré par `LetterPerLetterAnim` ou `Loader`) enrichit l\'expérience.')
    doc.add_paragraph('4. **Résultats** : À la fin, `ScoreActivity` affiche le score obtenu. L\'utilisateur peut également consulter ses meilleurs scores via `BestScoreActivity`.')

    # Conclusion
    doc.add_heading('5. Conclusion', level=1)
    doc.add_paragraph('En somme, le projet FunQuizz nous a permis de concrétiser les concepts théoriques du développement mobile moderne.')
    doc.add_paragraph('L\'adoption de l\'architecture MVVM couplée à Jetpack Compose a apporté une réponse efficace à notre problématique initiale, offrant une structure de code claire, testable et une interface utilisateur performante.')
    doc.add_paragraph('Pour aller plus loin, nous pourrions envisager d\'enrichir l\'application avec un mode multijoueur en temps réel ou de porter le code logique sur iOS grâce à Kotlin Multiplatform (KMP), rendant ainsi FunQuizz accessible à un public encore plus large.')

    doc.save(output_path)
    print(f"Rapport généré avec succès : {output_path}")

if __name__ == "__main__":
    generate_report()
