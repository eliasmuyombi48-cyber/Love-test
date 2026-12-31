from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.progressbar import ProgressBar
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, RoundedRectangle, Rectangle
from kivy.utils import platform
import urllib.parse, webbrowser

NIVEAUX = [
("Niveau 1 - Es-tu amoureux ?", [
("Tu penses a cette personne...", "Tout le temps", "Souvent", "Rarement"),
("Quand tu recois son message, tu...", "Souris tout seul", "Reponds vite", "Reponds plus tard"),
("Tu es jaloux quand elle parle a un autre ?", "Oui, beaucoup", "Un peu", "Pas du tout"),
("Tu connais ses gouts par coeur ?", "Oui, tout", "En partie", "Pas vraiment"),
("Tu ferais un long trajet juste pour la voir ?", "Sans hesiter", "Peut-etre", "Non"),
("Son bonheur passe avant le tien ?", "Oui, toujours", "Parfois", "Non"),
("Tu reves d'elle la nuit ?", "Souvent", "Parfois", "Jamais"),
("Tu gardes ses photos dans ton telephone ?", "Plein", "Quelques-unes", "Aucune"),
("Tu lui dis tout, meme tes secrets ?", "Tout", "Presque tout", "Tres peu"),
("Sans elle, ta journee est...", "Vide", "Normale mais moins bien", "Pareille"),
], [(14, "AMOUREUX FOU", "Ton coeur bat tres fort pour cette personne."), (7, "AMOUREUX CALME", "Tu fais confiance, tu es mature."), (0, "PAS ENCORE AMOUREUX", "C'est peut-etre juste de l'amitie pour le moment.")]),
("Niveau 2 - Es-tu jaloux ?", [
("Elle rit avec un autre garcon, tu...", "Tu t'enerves", "Tu observes", "Ca ne te derange pas"),
("Tu regardes son telephone en cachette ?", "Souvent", "Parfois", "Jamais"),
("Elle repond tard a ton message, tu penses...", "Elle parle a un autre", "Elle est occupee", "Rien de grave"),
("Tu lui demandes ou elle etait ?", "Toujours", "Parfois", "Rarement"),
("Son ex lui ecrit, tu reagis comment ?", "Colere", "Inquiet", "Calme"),
("Tu veux connaitre tous ses amis ?", "Oui, tous", "Les plus proches", "Pas besoin"),
("Elle sort sans toi, tu...", "Tu appelles souvent", "Un message suffit", "Tu la laisses tranquille"),
("Un garcon la complimente, tu...", "Tu te faches", "Tu es gene", "Tu es fier d'elle"),
("Tu compares ton couple aux autres ?", "Tout le temps", "Parfois", "Jamais"),
("La confiance dans un couple, c'est...", "Difficile", "Important mais fragile", "La base de tout"),
], [(14, "JALOUX EXTREME", "Attention, la jalousie peut detruire ton couple."), (7, "UN PEU JALOUX", "Normal, mais garde confiance."), (0, "ZERO JALOUSIE", "Tu as une confiance totale, bravo.")]),
("Niveau 3 - Es-tu fidele ?", [
("Une belle fille te drague, tu...", "Tu continues la discussion", "Tu reponds poliment puis tu pars", "Tu dis que tu es en couple"),
("Ton ex te reecrit, tu...", "Tu reponds en cachette", "Tu reponds brievement", "Tu ne reponds pas"),
("Tu as deja menti a ta copine ?", "Souvent", "Parfois, des petits mensonges", "Jamais"),
("En soiree sans elle, tu...", "Tu profites trop", "Tu restes sage", "Tu penses a elle"),
("Tu gardes des secrets dans ton telephone ?", "Oui", "Quelques-uns", "Non, rien a cacher"),
("Tromper une seule fois, c'est grave ?", "Pas si grave", "Grave, mais pardonnable", "Tres grave"),
("Tu regardes d'autres filles dans la rue ?", "Tout le temps", "Parfois, sans plus", "Rarement"),
("Si ta copine voyage longtemps, tu...", "Tu cherches une autre", "Tu attends difficilement", "Tu attends fidelement"),
("La fidelite pour toi, c'est...", "Impossible", "Difficile mais possible", "Naturel"),
("Tu pourrais pardonner une tromperie ?", "Oui, facilement", "Peut-etre une fois", "Jamais"),
], [(14, "FIDELE EN OR", "On peut te faire confiance les yeux fermes."), (7, "PLUTOT FIDELE", "Tu fais des efforts, continue."), (0, "DANGER", "La fidelite n'est pas encore ton fort.")]),
("Niveau 4 - Quel amoureux es-tu ?", [
("Pour son anniversaire, tu...", "Grande surprise", "Un cadeau simple", "Tu oublies parfois"),
("Elle est triste, tu...", "Tu la consoles longtemps", "Tu l'ecoutes", "Tu ne sais pas quoi faire"),
("Tu lui dis je t'aime...", "Tous les jours", "Parfois", "Rarement"),
("Un dimanche a deux, tu choisis...", "Sortie romantique", "Film a la maison", "Chacun de son cote"),
("Tu te souviens de la date de votre rencontre ?", "Par coeur", "A peu pres", "Pas du tout"),
("Elle a un probleme, tu...", "Tu trouves une solution", "Tu l'aides comme tu peux", "Tu la laisses gerer"),
("Les petits mots doux, c'est...", "Ton habitude", "De temps en temps", "Pas ton style"),
("Tu presentes ta copine a ta famille ?", "Avec fierte", "Quand c'est serieux", "Tu evites"),
("En cas de dispute, tu...", "Tu cherches la paix", "Tu attends que ca passe", "Tu boudes longtemps"),
("Ton reve avec elle, c'est...", "Le mariage", "Voyager ensemble", "On verra"),
], [(14, "AMOUREUX ROMANTIQUE", "Tu es le copain reve de toutes les filles."), (7, "AMOUREUX EQUILIBRE", "Romantique quand il faut."), (0, "AMOUREUX DISTANT", "Montre un peu plus tes sentiments.")]),
]
NIVEAUX += [
("Niveau 5 - Ton couple va-t-il durer ?", [
("Vous vous disputez souvent ?", "Presque jamais", "Parfois", "Tout le temps"),
("Vous parlez de l'avenir ensemble ?", "Souvent", "Parfois", "Jamais"),
("Tu connais sa famille ?", "Tres bien", "Un peu", "Pas du tout"),
("Vous avez des projets communs ?", "Oui, plusieurs", "Un ou deux", "Aucun"),
("Apres une dispute, vous...", "Vous vous reconciliez vite", "Ca prend du temps", "Vous ne vous parlez plus"),
("Tu la soutiens dans ses reves ?", "Toujours", "Quand je peux", "Rarement"),
("Vous riez ensemble ?", "Tous les jours", "Souvent", "Rarement"),
("Tu acceptes ses defauts ?", "Oui, je les aime", "Je fais avec", "Ils m'enervent"),
("La distance vous ferait peur ?", "Non, on tiendrait", "Un peu", "Oui, ca casserait tout"),
("Tu te vois avec elle dans 5 ans ?", "Certain", "Peut-etre", "Pas sur"),
], [(14, "COUPLE SOLIDE", "Votre histoire peut durer tres longtemps."), (7, "COUPLE EN CONSTRUCTION", "Avec des efforts, ca peut durer."), (0, "COUPLE FRAGILE", "Il faut beaucoup communiquer.")]),
("Niveau 6 - Es-tu pret pour le mariage ?", [
("Tu as un travail stable ?", "Oui", "En cours", "Pas encore"),
("Tu sais gerer ton argent ?", "Tres bien", "Ca va", "Difficilement"),
("Vivre avec la meme personne toute ta vie ?", "C'est mon reve", "Oui, si c'est la bonne", "Ca me fait peur"),
("Tu sais cuisiner et faire le menage ?", "Oui, tout", "Un peu", "Pas du tout"),
("Les enfants, tu en veux ?", "Oui, bientot", "Plus tard", "Pas sur"),
("Tu regles les problemes calmement ?", "Toujours", "Souvent", "Je m'enerve vite"),
("Ta famille approuve ta relation ?", "Oui, totalement", "En partie", "Non"),
("Tu as deja parle mariage avec elle ?", "Oui, serieusement", "En blaguant", "Jamais"),
("Partager ton salaire, c'est...", "Normal", "Possible", "Difficile"),
("Le mariage pour toi, c'est...", "Un engagement sacre", "Une etape importante", "Juste un papier"),
], [(14, "PRET POUR LE MARIAGE", "Il ne manque que la demande."), (7, "PRESQUE PRET", "Encore quelques preparations."), (0, "PAS ENCORE PRET", "Prends ton temps, construis-toi d'abord.")]),
("Niveau 7 - Sais-tu draguer ?", [
("Tu abordes une fille comment ?", "Avec confiance et sourire", "Timidement", "Je n'ose pas"),
("Ton premier message, c'est...", "Original et drole", "Salut, ca va ?", "Je n'ecris pas en premier"),
("Tu sais faire rire une fille ?", "Facilement", "Parfois", "Difficilement"),
("Ton style vestimentaire ?", "Toujours propre et soigne", "Correct", "Je ne fais pas attention"),
("Tu complimentes comment ?", "Avec sincerite", "Classique", "Je ne sais pas complimenter"),
("Elle ne repond pas, tu...", "Tu restes cool", "Tu renvoies un message", "Tu insistes beaucoup"),
("Tu sais ecouter ?", "Oui, tres bien", "Ca depend", "Je parle beaucoup de moi"),
("Un rendez-vous ideal ?", "Endroit sympa et simple", "Cafe tranquille", "Je ne sais pas"),
("Tu as confiance en toi ?", "Oui", "Ca depend des jours", "Pas vraiment"),
("Le respect envers les filles, c'est...", "Essentiel", "Important", "Je n'y pense pas"),
], [(14, "DRAGUEUR PRO", "Tu sais charmer avec respect."), (7, "DRAGUEUR MOYEN", "Tu es sur la bonne voie."), (0, "TIMIDE", "Ose un peu plus, avec respect.")]),
("Niveau 8 - Ton coeur est-il libre ?", [
("Tu penses encore a ton ex ?", "Jamais", "Parfois", "Souvent"),
("Tu gardes des photos de ton ex ?", "Aucune", "Quelques-unes", "Plein"),
("Si ton ex revient, tu...", "Je refuse", "Je reflechis", "Je retourne avec elle"),
("Tu es pret pour une nouvelle histoire ?", "Oui, totalement", "Peut-etre", "Pas encore"),
("Une nouvelle fille te plait, tu...", "Je fonce", "J'hesite", "Je compare a mon ex"),
("Ta derniere rupture, c'etait...", "Il y a longtemps", "Il y a quelques mois", "Recemment"),
("Tu te sens bien seul ?", "Oui, je suis en paix", "Ca va", "Non, je me sens vide"),
("Les chansons d'amour te rendent...", "Heureux", "Nostalgique", "Triste"),
("Tu as pardonne a ton ex ?", "Oui, totalement", "En partie", "Jamais"),
("Ton coeur aujourd'hui, c'est...", "Libre et ouvert", "En guerison", "Encore bloque"),
], [(14, "COEUR LIBRE", "Tu es pret pour un nouvel amour."), (7, "COEUR EN GUERISON", "Encore un peu de temps."), (0, "COEUR BLOQUE", "Laisse le passe derriere toi.")]),
]

COMPAT = [
("Le week-end ideal ?", "Sortir ensemble", "Rester a la maison", "Voir des amis"),
("Tu preferes recevoir...", "Des mots doux", "Des cadeaux", "Du temps ensemble"),
("En dispute, tu...", "Tu parles calmement", "Tu prends du recul", "Tu eleves la voix"),
("Ton reve de vie ?", "Fonder une famille", "Reussir ma carriere", "Voyager partout"),
("L'argent dans le couple ?", "Tout partager", "Chacun son compte", "Ca depend"),
("Tu es plutot...", "Tres affectueux", "Affectueux parfois", "Reserve"),
("Les enfants ?", "Oui, plusieurs", "Oui, un ou deux", "Pas pour le moment"),
("Tu pardonnes facilement ?", "Oui", "Avec du temps", "Difficilement"),
("La jalousie ?", "Un peu, c'est normal", "Pas du tout", "Beaucoup"),
("Ton partenaire ideal est...", "Drole", "Attentionne", "Ambitieux"),
]
from kivy.uix.gridlayout import GridLayout
CREATEUR = "ELIAS 02"

class JeuApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=15, spacing=10)
        with self.layout.canvas.before:
            Color(1, 0.92, 0.95, 1)
            self.fond = Rectangle(pos=self.layout.pos, size=self.layout.size)
        self.layout.bind(pos=self.maj_fond, size=self.maj_fond)
        self.accueil()
        return self.layout

    def maj_fond(self, instance, valeur):
        self.fond.pos = self.layout.pos
        self.fond.size = self.layout.size

    def bouton(self, texte):
        btn = Button(text=texte, font_size=18, background_normal="", background_color=(0,0,0,0), color=(1,1,1,1), size_hint_y=None, height=72, bold=True, halign='center', valign='middle', text_size=(320,None))
        with btn.canvas.before:
            Color(0.75, 0.1, 0.3, 0.35)
            btn.ombre = RoundedRectangle(pos=(btn.x, btn.y-4), size=btn.size, radius=[25])
            Color(0.9, 0.2, 0.4, 1)
            btn.rect = RoundedRectangle(pos=btn.pos, size=btn.size, radius=[25])
        def maj(instance, valeur):
            btn.rect.pos = btn.pos
            btn.rect.size = btn.size
            btn.ombre.pos = (btn.x, btn.y-4)
            btn.ombre.size = btn.size
        btn.bind(pos=maj, size=maj)
        return btn

    def accueil(self):
        self.layout.clear_widgets()
        self.layout.add_widget(Label(text="<3 LOVE TEST <3", font_size=36, color=(0.9,0.1,0.3,1), bold=True, size_hint_y=None, height=60))
        self.layout.add_widget(Label(text="Decouvre quel amoureux tu es vraiment", font_size=16, color=(0.2,0.2,0.2,1), size_hint_y=None, height=35))
        grille = GridLayout(cols=1, spacing=12, size_hint_y=None, padding=5)
        grille.bind(minimum_height=grille.setter('height'))
        for i, (titre, q, r) in enumerate(NIVEAUX):
            btn = self.bouton(titre)
            btn.bind(on_press=lambda x, i=i: self.commencer(i))
            grille.add_widget(btn)
        btn = self.bouton("<3 Test de compatibilite <3")
        btn.bind(on_press=lambda x: self.commencer_compat())
        grille.add_widget(btn)
        btn = self.bouton("<3 Calculateur d'amour par prenoms <3")
        btn.bind(on_press=lambda x: self.ecran_calculateur())
        grille.add_widget(btn)
        scroll = ScrollView()
        scroll.add_widget(grille)
        self.layout.add_widget(scroll)
        self.layout.add_widget(Label(text=f"Cree par {CREATEUR}", font_size=15, color=(0.5,0.5,0.5,1), italic=True, size_hint_y=None, height=30))

    def commencer(self, i):
        self.mode = "niveau"
        self.niveau = i
        self.titre, self.questions, self.resultats = NIVEAUX[i]
        self.index = 0
        self.score = 0
        self.afficher_question()

    def commencer_compat(self):
        self.mode = "compat"
        self.questions = COMPAT
        self.joueur = 1
        self.reponses1 = []
        self.reponses2 = []
        self.index = 0
        self.afficher_question()

    def afficher_question(self):
        self.layout.clear_widgets()
        q = self.questions[self.index][0]
        if self.mode == "compat":
            titre = f"Joueur {self.joueur} - Question {self.index+1}/{len(self.questions)}"
        else:
            titre = f"{self.titre}\nQuestion {self.index+1}/{len(self.questions)}"
        self.layout.add_widget(Label(text=titre, font_size=22, halign='center', color=(0.9,0.1,0.3,1), bold=True, size_hint_y=None, height=70))
        self.layout.add_widget(ProgressBar(max=len(self.questions), value=self.index+1, size_hint_y=None, height=20))
        self.layout.add_widget(Label(text="", size_hint_y=0.25))
        self.layout.add_widget(Label(text=q, font_size=25, halign='center', valign='middle', text_size=(330,None), color=(0.2,0.2,0.2,1), bold=True, size_hint_y=None, height=130))
        self.layout.add_widget(Label(text="", size_hint_y=0.15))
        for i, choix in enumerate(self.questions[self.index][1:]):
            btn = self.bouton(choix)
            btn.bind(on_press=lambda x, i=i: self.repondre(i))
            self.layout.add_widget(btn)

    def repondre(self, i):
        if self.mode == "compat":
            if self.joueur == 1:
                self.reponses1.append(i)
            else:
                self.reponses2.append(i)
        else:
            self.score += i if self.niveau == 2 else 2 - i
        self.index += 1
        if self.index < len(self.questions):
            self.afficher_question()
        elif self.mode == "compat" and self.joueur == 1:
            self.joueur = 2
            self.index = 0
            self.afficher_question()
        elif self.mode == "compat":
            points = sum(1 for a, b in zip(self.reponses1, self.reponses2) if a == b)
            pourcent = points * 10
            self.afficher_resultat("COMPATIBILITE", f"Vous etes compatibles a {pourcent}% !")
        else:
            for seuil, titre, desc in self.resultats:
                if self.score >= seuil:
                    self.afficher_resultat(titre, desc)
                    break

    def afficher_resultat(self, titre, desc):
        self.layout.clear_widgets()
        self.layout.add_widget(Label(text="", size_hint_y=0.3))
        self.layout.add_widget(Label(text=titre, font_size=30, halign='center', text_size=(340,None), color=(0.9,0.1,0.3,1), bold=True, size_hint_y=None, height=90))
        self.layout.add_widget(Label(text=desc, font_size=20, halign='center', valign='middle', text_size=(330,None), color=(0.2,0.2,0.2,1), size_hint_y=None, height=100))
        self.layout.add_widget(Label(text="", size_hint_y=0.3))
        msg = f"Mon resultat au LOVE TEST : {titre} - {desc}"
        btn = self.bouton("Partager sur WhatsApp")
        btn.bind(on_press=lambda x: webbrowser.open("https://wa.me/?text=" + urllib.parse.quote(msg)))
        self.layout.add_widget(btn)
        btn = self.bouton("Retour a l'accueil")
        btn.bind(on_press=lambda x: self.accueil())
        self.layout.add_widget(btn)

    def ecran_calculateur(self):
        self.layout.clear_widgets()
        self.layout.add_widget(Label(text="Calculateur d'amour", font_size=28, color=(0.9,0.1,0.3,1), bold=True, size_hint_y=None, height=60))
        self.layout.add_widget(Label(text="", size_hint_y=0.2))
        self.prenom1 = TextInput(hint_text="Ton prenom", multiline=False, font_size=20, size_hint_y=None, height=60, halign='center')
        self.prenom2 = TextInput(hint_text="Son prenom", multiline=False, font_size=20, size_hint_y=None, height=60, halign='center')
        self.layout.add_widget(self.prenom1)
        self.layout.add_widget(self.prenom2)
        self.layout.add_widget(Label(text="", size_hint_y=0.2))
        btn = self.bouton("Calculer <3")
        btn.bind(on_press=lambda x: self.calculer_amour())
        self.layout.add_widget(btn)
        btn = self.bouton("Retour a l'accueil")
        btn.bind(on_press=lambda x: self.accueil())
        self.layout.add_widget(btn)

    def calculer_amour(self):
        p1 = self.prenom1.text.strip()
        p2 = self.prenom2.text.strip()
        if not p1 or not p2:
            return
        total = sum(ord(c) for c in (p1 + p2).lower())
        pourcent = 50 + (total % 51)
        self.afficher_resultat(f"{p1} + {p2}", f"Votre amour est de {pourcent}% !")

if __name__ == "__main__":
    JeuApp().run()
