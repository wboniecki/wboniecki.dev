#!/usr/bin/env python3
"""Builds the static pages of android.wboniecki.dev from the texts below.

Run from the repo root:  python3 _tools/build.py
Folders starting with "_" are not published by GitHub Pages (Jekyll), so this file stays private
to the repo. The generated HTML is committed and served as is.
"""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOST = "android.wboniecki.dev"
SITE = f"https://{HOST}"
DEV = {
    "name": "WIKTOR BONIECKI",
    "street": "ul. Marsz. Józefa Piłsudskiego 91-1",
    "city": "50-019 Wrocław",
    "email": "google@wboniecki.dev",
}
EFFECTIVE = {
    "en": "1 December 2026",
    "pl": "1 grudnia 2026",
    "de": "1. Dezember 2026",
    "es": "1 de diciembre de 2026",
    "fr": "1er décembre 2026",
}
COUNTRY = {"en": "Poland", "pl": "Polska", "de": "Polen", "es": "Polonia", "fr": "Pologne"}
LANG_NAMES = {"en": "English", "pl": "Polski", "de": "Deutsch", "es": "Español", "fr": "Français"}
ORDER = ["en", "pl", "de", "es", "fr"]

# OhMyHabits privacy policy. Polish is the source (ohmyhabits repo, docs/polityka-prywatnosci.md).
# Each section: (heading, paragraph). {contact} and {email} are filled in below.
POLICY = {
    "pl": {
        "title": "Polityka prywatności OhMyHabits",
        "effective": "Obowiązuje od",
        "sections": [
            ("W skrócie", "Nie zbieramy żadnych danych. Aplikacja działa bez konta i bez internetu. Wszystko, co wpiszesz, zostaje na Twoim telefonie. Nie mamy serwera, nie używamy analityki ani reklam."),
            ("Kto wydaje aplikację", "{contact}"),
            ("Co jest zapisane w aplikacji", "Twoje cele, odhaczone dni, pauzy, „moje dlaczego”, tagi, przypomnienia, ustawienia i użycia „Mam ochotę”. Część z tych informacji może dotyczyć zdrowia, np. picia alkoholu czy palenia. Wszystko jest zapisane w bazie na urządzeniu i nie mamy do tego dostępu."),
            ("Kopia Androida", "Jeśli masz włączoną kopię zapasową w telefonie, Android kopiuje dane aplikacji na Twoje konto Google. Robi to w postaci zaszyfrowanej i na zasadach Google. My tej kopii nie widzimy. Możesz ją wyłączyć w ustawieniach telefonu."),
            ("Eksport i import", "Plik z danymi zapisujesz sam, w wybranym przez siebie miejscu. Od tej chwili ten plik jest pod Twoją kontrolą."),
            ("Przypomnienia", "To powiadomienia planowane na telefonie. Nic nie jest wysyłane z zewnątrz ani na zewnątrz."),
            ("Google Play", "Pobranie aplikacji, oceny (także okno oceny w aplikacji) i raporty awarii obsługuje Google według własnej polityki prywatności. Od Google dostajemy zbiorcze statystyki i techniczne raporty awarii (model urządzenia, wersja Androida, miejsce błędu w kodzie). Nie ma w nich treści z aplikacji."),
            ("Linki do innych stron", "Strony pomocy, np. KCPU czy Find A Helpline, otwierają się w przeglądarce. Obowiązują tam ich zasady."),
            ("Dla kogo", "Aplikacja nie jest przeznaczona dla dzieci poniżej 13 lat."),
            ("Usunięcie danych", "Odinstalowanie aplikacji usuwa dane z telefonu. Kopię Androida usuniesz w ustawieniach konta Google, a pliki eksportu usuwasz sam."),
            ("Twoje prawa", "Nie przetwarzamy Twoich danych, więc nie mamy czego udostępnić ani usunąć. Z pytaniami pisz na {email}. Masz też prawo złożyć skargę do Prezesa Urzędu Ochrony Danych Osobowych."),
            ("Zmiany", "Jeśli to się zmieni (np. w aplikacji pojawią się reklamy), zaktualizujemy tę politykę przed wydaniem takiej wersji."),
        ],
    },
    "en": {
        "title": "OhMyHabits Privacy Policy",
        "effective": "Effective from",
        "sections": [
            ("In short", "We don’t collect any data. The app works without an account and without the internet. Everything you enter stays on your phone. We have no server and use no analytics or ads."),
            ("Who publishes the app", "{contact}"),
            ("What the app stores", "Your goals, checked days, pauses, “my why”, tags, reminders, settings and uses of “I have an urge”. Some of this may be about your health, such as drinking or smoking. It is all stored in a database on your device, and we have no access to it."),
            ("Android backup", "If backup is turned on on your phone, Android copies the app’s data to your Google account. The copy is encrypted and handled under Google’s terms. We can’t see it. You can turn it off in your phone’s settings."),
            ("Export and import", "You save the data file yourself, wherever you choose. From then on, the file is in your hands."),
            ("Reminders", "Reminders are notifications scheduled on your phone. Nothing is sent to or from anywhere else."),
            ("Google Play", "Downloads, ratings (including the rating window in the app) and crash reports are handled by Google under its own privacy policy. Google gives us aggregate statistics and technical crash reports (device model, Android version, where in the code the error happened). They contain nothing you entered in the app."),
            ("Links to other sites", "Help pages, such as Find A Helpline, open in your browser. Their own rules apply there."),
            ("Who it’s for", "The app is not meant for children under 13."),
            ("Deleting your data", "Uninstalling the app deletes its data from your phone. You can delete the Android backup in your Google account settings, and you delete export files yourself."),
            ("Your rights", "We don’t process your data, so there is nothing for us to share or delete. If you have questions, write to {email}. You also have the right to lodge a complaint with a data protection authority: in Poland, the President of the Personal Data Protection Office (UODO), or the authority in the country where you live."),
            ("Changes", "If this changes (for example, if ads come to the app), we will update this policy before releasing that version."),
        ],
    },
    "de": {
        "title": "Datenschutzerklärung von OhMyHabits",
        "effective": "Gültig ab",
        "sections": [
            ("Kurz gesagt", "Wir erheben keine Daten. Die App funktioniert ohne Konto und ohne Internet. Alles, was du eingibst, bleibt auf deinem Handy. Wir haben keinen Server und nutzen weder Analyse-Tools noch Werbung."),
            ("Wer die App anbietet", "{contact}"),
            ("Was die App speichert", "Deine Ziele, abgehakten Tage, Pausen, „mein Warum“, Labels, Erinnerungen, Einstellungen und Nutzungen von „Ich habe Verlangen“. Einiges davon kann deine Gesundheit betreffen, etwa Alkohol oder Rauchen. Alles ist in einer Datenbank auf deinem Gerät gespeichert, und wir haben keinen Zugriff darauf."),
            ("Android-Sicherung", "Wenn die Sicherung auf deinem Handy eingeschaltet ist, kopiert Android die Daten der App in dein Google-Konto. Die Kopie ist verschlüsselt und unterliegt den Bedingungen von Google. Wir können sie nicht sehen. Du kannst sie in den Einstellungen deines Handys ausschalten."),
            ("Export und Import", "Die Datei mit deinen Daten speicherst du selbst, an einem Ort deiner Wahl. Ab dann liegt sie in deiner Hand."),
            ("Erinnerungen", "Erinnerungen sind Benachrichtigungen, die auf deinem Handy geplant werden. Nichts wird nach außen oder von außen gesendet."),
            ("Google Play", "Downloads, Bewertungen (auch das Bewertungsfenster in der App) und Absturzberichte verarbeitet Google nach seiner eigenen Datenschutzerklärung. Von Google erhalten wir zusammengefasste Statistiken und technische Absturzberichte (Gerätemodell, Android-Version, Stelle des Fehlers im Code). Sie enthalten nichts, was du in der App eingegeben hast."),
            ("Links zu anderen Seiten", "Hilfeseiten, etwa Find A Helpline, öffnen sich in deinem Browser. Dort gelten deren eigene Regeln."),
            ("Für wen", "Die App ist nicht für Kinder unter 13 Jahren gedacht."),
            ("Daten löschen", "Wenn du die App deinstallierst, werden ihre Daten von deinem Handy gelöscht. Die Android-Sicherung löschst du in den Einstellungen deines Google-Kontos, Exportdateien löschst du selbst."),
            ("Deine Rechte", "Wir verarbeiten deine Daten nicht, also gibt es nichts, was wir herausgeben oder löschen könnten. Bei Fragen schreib an {email}. Du hast außerdem das Recht, dich bei einer Datenschutzaufsichtsbehörde zu beschweren: in Polen beim Präsidenten des Amtes für den Schutz personenbezogener Daten (UODO) oder bei der Behörde in deinem Land."),
            ("Änderungen", "Falls sich das ändert (zum Beispiel, wenn Werbung in die App kommt), aktualisieren wir diese Erklärung, bevor wir eine solche Version veröffentlichen."),
        ],
    },
    "es": {
        "title": "Política de privacidad de OhMyHabits",
        "effective": "En vigor desde el",
        "sections": [
            ("En resumen", "No recogemos ningún dato. La app funciona sin cuenta y sin internet. Todo lo que escribes se queda en tu teléfono. No tenemos servidor y no usamos analítica ni anuncios."),
            ("Quién publica la app", "{contact}"),
            ("Qué guarda la app", "Tus metas, días marcados, pausas, «mi porqué», etiquetas, recordatorios, ajustes y usos de «Tengo ganas». Parte de esta información puede referirse a tu salud, por ejemplo al alcohol o al tabaco. Todo se guarda en una base de datos en tu dispositivo y no tenemos acceso a ella."),
            ("Copia de Android", "Si tienes activada la copia de seguridad en tu teléfono, Android copia los datos de la app en tu cuenta de Google. La copia está cifrada y se rige por las condiciones de Google. Nosotros no podemos verla. Puedes desactivarla en los ajustes del teléfono."),
            ("Exportar e importar", "El archivo con tus datos lo guardas tú, donde quieras. A partir de ese momento está en tus manos."),
            ("Recordatorios", "Son notificaciones programadas en tu teléfono. No se envía nada ni desde fuera ni hacia fuera."),
            ("Google Play", "Las descargas, las valoraciones (también la ventana de valoración dentro de la app) y los informes de fallos los gestiona Google según su propia política de privacidad. De Google recibimos estadísticas agregadas e informes técnicos de fallos (modelo del dispositivo, versión de Android, lugar del error en el código). No contienen nada de lo que escribes en la app."),
            ("Enlaces a otras páginas", "Las páginas de ayuda, como Find A Helpline, se abren en tu navegador. Allí se aplican sus propias normas."),
            ("Para quién es", "La app no está pensada para menores de 13 años."),
            ("Borrar tus datos", "Al desinstalar la app se borran sus datos del teléfono. La copia de Android la borras en los ajustes de tu cuenta de Google, y los archivos exportados los borras tú."),
            ("Tus derechos", "No tratamos tus datos, así que no tenemos nada que facilitar ni borrar. Si tienes preguntas, escribe a {email}. También tienes derecho a presentar una reclamación ante una autoridad de protección de datos: en Polonia, el Presidente de la Oficina de Protección de Datos Personales (UODO), o la autoridad de tu país."),
            ("Cambios", "Si esto cambia (por ejemplo, si la app incluye anuncios), actualizaremos esta política antes de publicar esa versión."),
        ],
    },
    "fr": {
        "title": "Politique de confidentialité d’OhMyHabits",
        "effective": "En vigueur depuis le",
        "sections": [
            ("En bref", "Nous ne collectons aucune donnée. L’appli fonctionne sans compte et sans internet. Tout ce que tu saisis reste sur ton téléphone. Nous n’avons pas de serveur et n’utilisons ni outils d’analyse ni publicité."),
            ("Qui publie l’appli", "{contact}"),
            ("Ce que l’appli enregistre", "Tes objectifs, jours cochés, pauses, « mon pourquoi », étiquettes, rappels, réglages et utilisations de « J’ai envie ». Une partie de ces informations peut concerner ta santé, par exemple l’alcool ou le tabac. Tout est enregistré dans une base de données sur ton appareil, et nous n’y avons pas accès."),
            ("Sauvegarde Android", "Si la sauvegarde est activée sur ton téléphone, Android copie les données de l’appli sur ton compte Google. La copie est chiffrée et soumise aux conditions de Google. Nous ne pouvons pas la voir. Tu peux la désactiver dans les réglages du téléphone."),
            ("Export et import", "Le fichier de données, c’est toi qui l’enregistres, où tu veux. À partir de là, il est entre tes mains."),
            ("Rappels", "Les rappels sont des notifications programmées sur ton téléphone. Rien n’est envoyé vers l’extérieur ni reçu de l’extérieur."),
            ("Google Play", "Les téléchargements, les notes (y compris la fenêtre de notation dans l’appli) et les rapports de plantage sont gérés par Google selon sa propre politique de confidentialité. Google nous transmet des statistiques globales et des rapports techniques de plantage (modèle de l’appareil, version d’Android, endroit de l’erreur dans le code). Ils ne contiennent rien de ce que tu saisis dans l’appli."),
            ("Liens vers d’autres sites", "Les pages d’aide, comme Alcool Info Service ou Find A Helpline, s’ouvrent dans ton navigateur. Leurs propres règles s’y appliquent."),
            ("Pour qui", "L’appli n’est pas destinée aux enfants de moins de 13 ans."),
            ("Supprimer tes données", "Désinstaller l’appli supprime ses données de ton téléphone. La sauvegarde Android se supprime dans les réglages de ton compte Google, et les fichiers exportés, c’est toi qui les supprimes."),
            ("Tes droits", "Nous ne traitons pas tes données, donc nous n’avons rien à communiquer ni à supprimer. Pour toute question, écris à {email}. Tu as aussi le droit d’introduire une réclamation auprès d’une autorité de protection des données : en Pologne, le Président de l’Office de protection des données personnelles (UODO), ou l’autorité de ton pays (en France, la CNIL)."),
            ("Modifications", "Si cela change (par exemple si des publicités arrivent dans l’appli), nous mettrons à jour cette politique avant de publier cette version."),
        ],
    },
}

PAGE = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="/favicon.png">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="stylesheet" href="/assets/style.css">
{alternates}
</head>
<body>
<main>
{body}
</main>
</body>
</html>
"""


def contact(lang: str) -> str:
    email = DEV["email"]
    return (
        f'{escape(DEV["name"])}<br>{escape(DEV["street"])}<br>{escape(DEV["city"])}, '
        f'{escape(COUNTRY[lang])}<br><a href="mailto:{email}">{email}</a>'
    )


def policy_path(lang: str) -> str:
    return "/ohmyhabits/privacy/" if lang == "en" else f"/ohmyhabits/privacy/{lang}/"


def policy_page(lang: str) -> str:
    p = POLICY[lang]
    email = DEV["email"]
    mail = f'<a href="mailto:{email}">{email}</a>'
    sections = []
    for heading, text in p["sections"]:
        html = escape(text).replace("{contact}", contact(lang)).replace("{email}", mail)
        sections.append(f"<section>\n<h2>{escape(heading)}</h2>\n<p>{html}</p>\n</section>")
    langs = " ".join(
        f'<a href="{policy_path(l)}"{" aria-current=\"page\"" if l == lang else ""} lang="{l}">'
        f"{LANG_NAMES[l]}</a>"
        for l in ORDER
    )
    body = f"""<nav class="langs">{langs}</nav>
<header class="app">
<img src="/ohmyhabits/icon.png" width="64" height="64" alt="">
<div>
<h1>{escape(p["title"])}</h1>
<p class="muted">{escape(p["effective"])} {escape(EFFECTIVE[lang])}</p>
</div>
</header>
{chr(10).join(sections)}
<footer><a href="/">{HOST}</a></footer>"""
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{l}" href="{SITE}{policy_path(l)}">' for l in ORDER
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{SITE}{policy_path("en")}">'
    return PAGE.format(
        lang=lang,
        title=escape(p["title"]),
        description=escape(p["sections"][0][1]),
        alternates=alternates,
        body=body,
    )


def home_page() -> str:
    body = f"""<header class="dev">
<h1>{HOST}</h1>
<p class="muted">Small, calm apps by Wiktor Boniecki.</p>
</header>
<section class="card">
<img src="/ohmyhabits/icon.png" width="64" height="64" alt="">
<div>
<h2>OhMyHabits</h2>
<p>A gentle goal tracker: habits to start and habits to quit, with no shame for breaks.</p>
<p><a href="/ohmyhabits/privacy/">Privacy policy</a> · <a href="/ohmyhabits/privacy/pl/" lang="pl">Polityka prywatności</a></p>
</div>
</section>
<footer><a href="mailto:google@wboniecki.dev">google@wboniecki.dev</a></footer>"""
    return PAGE.format(
        lang="en",
        title=HOST,
        description="Apps by Wiktor Boniecki.",
        alternates="",
        body=body,
    )


def write(path: str, html: str) -> None:
    out = ROOT / path.lstrip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    write("/", home_page())
    for lang in ORDER:
        write(policy_path(lang), policy_page(lang))
