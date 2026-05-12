from kivy.config import Config

# -----------------------------
# TAMAÑO TIPO TELÉFONO
# -----------------------------
Config.set('graphics', 'width', '390')
Config.set('graphics', 'height', '844')
Config.set('graphics', 'resizable', False)

import webbrowser

from kivy.lang import Builder
from kivymd.app import MDApp
from kivy.uix.screenmanager import Screen
from kivymd.toast import toast

from kivymd.uix.dialog import MDDialog
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDFlatButton, MDRaisedButton
from kivymd.uix.boxlayout import MDBoxLayout


KV = '''
ScreenManager:
    HomeScreen:
    CursosScreen:
    DetalleScreen:


<HomeScreen>:
    name: "home"

    MDBoxLayout:
        orientation: "vertical"

        MDTopAppBar:
            title: "AYUDANDOTEQUIX"

        MDBoxLayout:
            orientation: "vertical"
            padding: 30
            spacing: 25

            Widget:

            MDLabel:
                text: "Impulsa tu futuro"
                halign: "center"
                font_style: "H3"
                bold: True

            MDLabel:
                text: "Cursos prácticos para aprender habilidades reales"
                halign: "center"
                theme_text_color: "Secondary"

            MDRaisedButton:
                text: "Explorar cursos"
                pos_hint: {"center_x": .5}
                size_hint_x: .8
                on_release: app.ir_cursos()

            Widget:


<CursosScreen>:
    name: "cursos"

    MDBoxLayout:
        orientation: "vertical"

        MDTopAppBar:
            title: "Explorar cursos"
            left_action_items: [["arrow-left", lambda x: app.ir_home()]]

        ScrollView:

            MDBoxLayout:
                orientation: "vertical"
                padding: 20
                spacing: 20
                size_hint_y: None
                height: self.minimum_height

                # PLOMERÍA
                MDCard:
                    orientation: "vertical"
                    padding: 15
                    spacing: 10
                    size_hint_y: None
                    height: "220dp"
                    radius: [20]
                    elevation: 3

                    MDLabel:
                        text: "Plomería Básica"
                        bold: True
                        halign: "center"

                    MDLabel:
                        text: "Instalación y reparación de tuberías"
                        halign: "center"
                        theme_text_color: "Secondary"

                    MDRaisedButton:
                        text: "Ver curso"
                        pos_hint: {"center_x": .5}
                        on_release: app.seleccionar("Plomería")

                # ELECTRICIDAD
                MDCard:
                    orientation: "vertical"
                    padding: 15
                    spacing: 10
                    size_hint_y: None
                    height: "220dp"
                    radius: [20]
                    elevation: 3

                    MDLabel:
                        text: "Electricidad Básica"
                        bold: True
                        halign: "center"

                    MDLabel:
                        text: "Instalaciones eléctricas seguras"
                        halign: "center"
                        theme_text_color: "Secondary"

                    MDRaisedButton:
                        text: "Ver curso"
                        pos_hint: {"center_x": .5}
                        on_release: app.seleccionar("Electricidad")

                # CARPINTERÍA
                MDCard:
                    orientation: "vertical"
                    padding: 15
                    spacing: 10
                    size_hint_y: None
                    height: "220dp"
                    radius: [20]
                    elevation: 3

                    MDLabel:
                        text: "Carpintería"
                        bold: True
                        halign: "center"

                    MDLabel:
                        text: "Trabajo en madera y herramientas"
                        halign: "center"
                        theme_text_color: "Secondary"

                    MDRaisedButton:
                        text: "Ver curso"
                        pos_hint: {"center_x": .5}
                        on_release: app.seleccionar("Carpintería")

                # DISEÑO
                MDCard:
                    orientation: "vertical"
                    padding: 15
                    spacing: 10
                    size_hint_y: None
                    height: "220dp"
                    radius: [20]
                    elevation: 3

                    MDLabel:
                        text: "Diseño Gráfico"
                        bold: True
                        halign: "center"

                    MDLabel:
                        text: "Creatividad digital"
                        halign: "center"
                        theme_text_color: "Secondary"

                    MDRaisedButton:
                        text: "Ver curso"
                        pos_hint: {"center_x": .5}
                        on_release: app.seleccionar("Diseño Gráfico")

                # COMPUTACIÓN
                MDCard:
                    orientation: "vertical"
                    padding: 15
                    spacing: 10
                    size_hint_y: None
                    height: "220dp"
                    radius: [20]
                    elevation: 3

                    MDLabel:
                        text: "Computación Básica"
                        bold: True
                        halign: "center"

                    MDLabel:
                        text: "Uso de herramientas digitales"
                        halign: "center"
                        theme_text_color: "Secondary"

                    MDRaisedButton:
                        text: "Ver curso"
                        pos_hint: {"center_x": .5}
                        on_release: app.seleccionar("Computación")


<DetalleScreen>:
    name: "detalle"

    MDBoxLayout:
        orientation: "vertical"

        MDTopAppBar:
            title: "Detalle del curso"
            left_action_items: [["arrow-left", lambda x: app.ir_cursos()]]

        ScrollView:

            MDBoxLayout:
                orientation: "vertical"
                padding: 25
                spacing: 25
                size_hint_y: None
                height: self.minimum_height

                MDLabel:
                    text: app.curso
                    halign: "center"
                    font_style: "H4"
                    bold: True
                    size_hint_y: None
                    height: self.texture_size[1]

                MDCard:
                    padding: 20
                    radius: [20]
                    elevation: 2
                    size_hint_y: None
                    height: "120dp"

                    MDLabel:
                        text: "Aprende habilidades reales con videos y evaluación."
                        halign: "center"
                        theme_text_color: "Secondary"

                MDRaisedButton:
                    text: "VER VIDEO DEL CURSO"
                    pos_hint: {"center_x": .5}
                    size_hint_x: .9
                    on_release: app.abrir_video()

                MDRaisedButton:
                    text: "INSCRIBIRSE"
                    pos_hint: {"center_x": .5}
                    size_hint_x: .9
                    on_release: app.inscribirse()

                MDRaisedButton:
                    text: "CURSO FINALIZADO"
                    pos_hint: {"center_x": .5}
                    size_hint_x: .9
                    md_bg_color: 0, 0.7, 0.2, 1
                    on_release: app.examen()

                Widget:
                    size_hint_y: None
                    height: "50dp"
'''


class HomeScreen(Screen):
    pass


class CursosScreen(Screen):
    pass


class DetalleScreen(Screen):
    pass


class MainApp(MDApp):

    curso = ""

    videos = {
        "Plomería": "https://www.youtube.com/watch?v=OFw0ERX0iYc",
        "Electricidad": "https://www.youtube.com/watch?v=m4Jm8YwNQ1M",
        "Carpintería": "https://www.youtube.com/watch?v=AHauRpxsmt8",
        "Diseño Gráfico": "https://www.youtube.com/watch?v=1QfeqDyMUx4",
        "Computación": "https://www.youtube.com/watch?v=Qw0K5mPK1sA"
    }

    preguntas = {
        "Plomería": [
            ("¿Qué herramienta sirve para cortar tubos?", "cortador"),
            ("¿Qué transporta una tubería?", "agua"),
        ],

        "Electricidad": [
            ("¿Qué energía usa la electricidad?", "corriente"),
            ("¿Qué protege una instalación eléctrica?", "fusible"),
        ],

        "Carpintería": [
            ("¿Qué material usa la carpintería?", "madera"),
            ("¿Qué herramienta corta madera?", "sierra"),
        ],

        "Diseño Gráfico": [
            ("¿Qué programa se usa para diseño?", "photoshop"),
            ("¿Qué se usa para crear logos?", "vector"),
        ],

        "Computación": [
            ("¿Qué dispositivo procesa datos?", "computadora"),
            ("¿Qué significa PC?", "personal computer"),
        ]
    }

    respuestas = []

    def build(self):

        self.theme_cls.primary_palette = "Blue"
        self.theme_cls.theme_style = "Light"

        return Builder.load_string(KV)

    def seleccionar(self, nombre):
        self.curso = nombre
        self.root.current = "detalle"

    def ir_home(self):
        self.root.current = "home"

    def ir_cursos(self):
        self.root.current = "cursos"

    # -----------------------------
    # ABRIR VIDEO
    # -----------------------------
    def abrir_video(self):

        link = self.videos.get(self.curso)

        if link:
            webbrowser.open(link)

    # -----------------------------
    # INSCRIPCIÓN
    # -----------------------------
    def inscribirse(self):

        self.nombre_field = MDTextField(
            hint_text="Tu nombre"
        )

        self.contacto_field = MDTextField(
            hint_text="Contacto"
        )

        box = MDBoxLayout(
            orientation="vertical",
            spacing="15dp",
            size_hint_y=None,
            height="160dp"
        )

        box.add_widget(self.nombre_field)
        box.add_widget(self.contacto_field)

        self.dialog = MDDialog(
            title="Inscribirse",
            type="custom",
            content_cls=box,
            buttons=[
                MDFlatButton(
                    text="Cancelar",
                    on_release=lambda x: self.dialog.dismiss()
                ),
                MDRaisedButton(
                    text="Guardar",
                    on_release=self.guardar_inscripcion
                ),
            ],
        )

        self.dialog.open()

    def guardar_inscripcion(self, *args):

        if not self.nombre_field.text or not self.contacto_field.text:
            toast("Completa todos los campos")
            return

        toast(f"Inscripción completada en {self.curso}")

        self.dialog.dismiss()

    # -----------------------------
    # EXAMEN
    # -----------------------------
    def examen(self):

        preguntas_curso = self.preguntas[self.curso]

        self.respuesta1 = MDTextField(
            hint_text=preguntas_curso[0][0]
        )

        self.respuesta2 = MDTextField(
            hint_text=preguntas_curso[1][0]
        )

        box = MDBoxLayout(
            orientation="vertical",
            spacing="15dp",
            size_hint_y=None,
            height="220dp"
        )

        box.add_widget(self.respuesta1)
        box.add_widget(self.respuesta2)

        self.dialog_examen = MDDialog(
            title="Evaluación Final",
            type="custom",
            content_cls=box,
            buttons=[
                MDRaisedButton(
                    text="Calificar",
                    on_release=self.calificar
                )
            ]
        )

        self.dialog_examen.open()

    # -----------------------------
    # CALIFICAR
    # -----------------------------
    def calificar(self, *args):

        preguntas_curso = self.preguntas[self.curso]

        puntos = 0

        if self.respuesta1.text.lower() == preguntas_curso[0][1]:
            puntos += 5

        if self.respuesta2.text.lower() == preguntas_curso[1][1]:
            puntos += 5

        self.dialog_examen.dismiss()

        if puntos >= 8:

            diploma = MDDialog(
                title="🎓 DIPLOMA OBTENIDO",
                text=f'''
FELICIDADES

Has aprobado el curso de:

{self.curso}

Calificación: {puntos}/10
''',
                buttons=[
                    MDRaisedButton(
                        text="Aceptar",
                        on_release=lambda x: diploma.dismiss()
                    )
                ]
            )

            diploma.open()

        else:

            fallo = MDDialog(
                title="Curso no aprobado",
                text=f"Tu calificación fue {puntos}/10",
                buttons=[
                    MDRaisedButton(
                        text="Intentar de nuevo",
                        on_release=lambda x: fallo.dismiss()
                    )
                ]
            )

            fallo.open()


MainApp().run()