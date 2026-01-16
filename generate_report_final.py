from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

def clean_document_after_cover(doc):
    cutoff_paragraph = None
    cutoff_index = -1
    for i, p in enumerate(doc.paragraphs):
        if "Matricules" in p.text or "Matricule" in p.text:
            cutoff_paragraph = p
            cutoff_index = i
            break
    
    if cutoff_index == -1:
        return

    body = doc.element.body
    cutoff_element = cutoff_paragraph._element
    found = False
    elements_to_remove = []
    
    for child in body:
        if found:
            elements_to_remove.append(child)
        if child == cutoff_element:
            found = True
            
    for element in elements_to_remove:
        body.remove(element)

def add_image_with_caption(doc, image_filename, caption, width_inches=2.0, fig_num=None):
    base_path = "g:\\3D_Objects\\Python_Works\\TPE INF 355 - FunQuizz"
    image_path = os.path.join(base_path, image_filename)
    
    if os.path.exists(image_path):
        # Add a bit of spacing before
        doc.add_paragraph()
        
        # Add paragraph for image
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        try:
            run.add_picture(image_path, width=Inches(width_inches))
        except Exception as e:
            print(f"Error adding picture {image_filename}: {e}")
            p.add_run(f"[Image manquante : {image_filename}]")
            return

        # Add caption
        # Format: "Figure X :" underlined, followed by caption normal
        caption_p = doc.add_paragraph()
        caption_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        prefix_text = f"Figure {fig_num} :"
        if fig_num is None:
             prefix_text = "Figure :"
             
        run_prefix = caption_p.add_run(prefix_text)
        run_prefix.underline = True
        run_prefix.bold = False
        run_prefix.italic = False
        run_prefix.font.size = Pt(10)
        
        run_caption = caption_p.add_run(f" {caption}")
        run_caption.bold = False
        run_caption.italic = False
        run_caption.font.size = Pt(10)

    else:
        print(f"Image not found: {image_path}")

def generate_report():
    base_path = "g:\\3D_Objects\\Python_Works\\TPE INF 355 - FunQuizz"
    source_path = os.path.join(base_path, "TPE INF 355 - GROUPE 27 - FunQuizz.docx")
    output_path = os.path.join(base_path, "Rapport_Final_FunQuizz.docx")
    
    if not os.path.exists(source_path):
        print(f"Error: Source file not found at {source_path}")
        return

    doc = Document(source_path)
    clean_document_after_cover(doc)
    
    # --- Page de Titre (Simulée ou suite) ---
    doc.add_page_break()
    try:
        title = doc.add_heading('Rapport de Projet : FunQuizz', 0)
    except KeyError:
        title = doc.add_paragraph('Rapport de Projet : FunQuizz')
        title.style = 'Normal'
        title.runs[0].bold = True
        title.runs[0].font.size = Pt(24)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Logo removed as requested

    doc.add_heading('Table des Matières', level=1)
    doc.add_paragraph('1. Introduction')
    doc.add_paragraph('2. Présentation du Sujet')
    doc.add_paragraph('3. Architecture Technique')
    doc.add_paragraph('4. Fonctionnalités et Parcours Utilisateur')
    doc.add_paragraph('5. Conclusion')
    doc.add_page_break()

    # --- 1. Introduction ---
    doc.add_heading('1. Introduction', level=1)
    doc.add_paragraph('Dans un contexte où le smartphone est un outil d\'apprentissage clé, nous avons conçu "FunQuizz", une application de culture générale (Projet 3). Pour répondre aux défis de fluidité et de maintenance, nous avons choisi l\'architecture MVVM et Jetpack Compose. Ce rapport détaille notre approche technique pour bâtir une application robuste débutant par la MainActivity.')

    # --- 2. Présentation du Sujet ---
    doc.add_heading('2. Présentation du Sujet', level=1)
    doc.add_paragraph('L\'objectif du projet (Projet 3 - INF355) était de réaliser une application de Quiz testant les connaissances de l\'utilisateur.')
    doc.add_paragraph('Les exigences principales comprenaient :')
    doc.add_paragraph('• La gestion complexe de la navigation entre les écrans.', style='List Paragraph')
    doc.add_paragraph('• La persistance et la gestion des états (scores, réponse sélectionnée).', style='List Paragraph')
    doc.add_paragraph('• L\'utilisation d\'une architecture logicielle robuste.', style='List Paragraph')

    # --- 3. Architecture Technique ---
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

    doc.add_heading('3.3 Structure du Projet (src)', level=2)
    doc.add_paragraph('Le code est modulaire :')
    doc.add_paragraph('• com.ever.funquizz.model : Entités de données.')
    doc.add_paragraph('• com.ever.funquizz.repository : Accès aux données.')
    doc.add_paragraph('• com.ever.funquizz.viewmodel : Logique métier.')
    doc.add_paragraph('• com.ever.funquizz.ui : UI (Activités, Composants).')
    
    # --- 4. Fonctionnalités ---
    doc.add_heading('4. Fonctionnalités et Parcours Utilisateur', level=1)
    
    doc.add_heading('4.1 Démarrage et Configuration', level=2)
    doc.add_paragraph('L\'application démarre sur l\'écran d\'accueil (StartActivity) qui permet d\'accéder aux paramètres ou de commencer une partie.')
    
    # Image: Debut.jpg and Paramètres.jpg
    # Using a table to put them side-by-side if possible, but sequential is safer for docx lib
    add_image_with_caption(doc, "Debut.jpg", "Écran d'Accueil", width_inches=1.8, fig_num=1)
    add_image_with_caption(doc, "Paramètres.jpg", "Écran Paramètres", width_inches=1.8, fig_num=2)

    doc.add_paragraph('L\'utilisateur sélectionne ensuite le domaine de connaissances (Catégorie) et le niveau de difficulté.')
    add_image_with_caption(doc, "Catégorie.jpg", "Sélection de la Catégorie", width_inches=1.8, fig_num=3)
    add_image_with_caption(doc, "Sous Catégorie.jpg", "Sélection de la Sous-Catégorie", width_inches=1.8, fig_num=4)
    add_image_with_caption(doc, "Niveau.jpg", "Choix du Niveau", width_inches=1.8, fig_num=5)

    doc.add_page_break()
    doc.add_heading('4.2 Le Jeu (Quiz)', level=2)
    doc.add_paragraph('QuestionActivity orchestre le quiz. L\'interface réactive affiche la question, les choix multiples et un indicateur de progression.')
    
    add_image_with_caption(doc, "Question.jpg", "Interface d'une Question", width_inches=1.8, fig_num=6)
    
    doc.add_paragraph('Lorsqu\'une réponse est sélectionnée, un feedback visuel immédiat est fourni (Couleur, Animation).')
    # Validated / Failed / Chosen
    add_image_with_caption(doc, "Question Choisie.jpg", "Réponse Sélectionnée", width_inches=1.8, fig_num=7)
    # Using a slightly smaller width to try to fit more on page
    add_image_with_caption(doc, "Quesstion validée.jpg", "Réponse Correcte", width_inches=1.8, fig_num=8)
    add_image_with_caption(doc, "Question Ratée.jpg", "Mauvaise Réponse", width_inches=1.8, fig_num=9)

    doc.add_heading('4.3 Résultats', level=2)
    doc.add_paragraph('À la fin de la série de questions, le score final est calculé et affiché.')
    add_image_with_caption(doc, "Score.jpg", "Écran de Score Final", width_inches=1.8, fig_num=10)
    doc.add_paragraph('L\'utilisateur peut sauvegarder ses performances ou partager son résultat.')
    add_image_with_caption(doc, "ScreenShot.jpg", "Partage de Score", width_inches=1.8, fig_num=11)
    add_image_with_caption(doc, "Meilleur Score.jpg", "Historique des Meilleurs Scores", width_inches=1.8, fig_num=12)

    # --- 5. Conclusion ---
    doc.add_page_break()
    doc.add_heading('5. Conclusion', level=1)
    doc.add_paragraph('FunQuizz illustre la puissance du couple MVVM et Jetpack Compose pour créer des applications Android performantes. Cette architecture a résolu nos problèmes de gestion d\'état tout en offrant une base saine pour de futures évolutions, comme le multijoueur ou le portage iOS via Kotlin Multiplatform.')

    
    doc.save(output_path)
    print(f"Rapport généré avec succès : {output_path}")

if __name__ == "__main__":
    generate_report()
