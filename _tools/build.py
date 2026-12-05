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
    "en": "3 December 2026",
    "pl": "3 grudnia 2026",
    "de": "3. Dezember 2026",
    "es": "3 de diciembre de 2026",
    "fr": "3 décembre 2026",
}
COUNTRY = {"en": "Poland", "pl": "Polska", "de": "Polen", "es": "Polonia", "fr": "Pologne"}
LANG_NAMES = {"en": "English", "pl": "Polski", "de": "Deutsch", "es": "Español", "fr": "Français"}
ORDER = ["en", "pl", "de", "es", "fr"]

# OhMyHabits privacy policy, version 2 (ads banner, 16+, US), effective 3 December 2026 with the
# first build with ads (versionCode 2). Polish is the source (ohmyhabits repo, docs/polityka-prywatnosci.md).
# Each section: (heading, paragraph). {contact} and {email} are filled in below.
POLICY = {
    "pl": {
        "title": "Polityka prywatności OhMyHabits",
        "effective": "Obowiązuje od",
        "sections": [
            ("W skrócie", "Wszystko, co wpiszesz w aplikacji, zostaje na Twoim urządzeniu. Nie mamy serwera ani kont i nie używamy analityki. Jedyny wyjątek to baner reklamowy na dole ekranu. Wyświetla go Google AdMob, który zbiera do tego dane techniczne o urządzeniu. Twoje cele i notatki nigdy nie trafiają do reklam."),
            ("Kto wydaje aplikację", "{contact}"),
            ("Co jest zapisane w aplikacji", "Twoje cele, odhaczone dni, pauzy, „moje dlaczego”, tagi, przypomnienia, ustawienia i użycia „Mam ochotę”. Część z tych informacji może dotyczyć zdrowia, np. picia alkoholu czy palenia. Wszystko jest zapisane w bazie na urządzeniu i nie mamy do tego dostępu."),
            ("Reklamy", "Na dole ekranu wyświetla się baner Google AdMob. Pakiet reklamowy Google zbiera i wysyła do Google identyfikator reklamowy urządzenia, adres IP (Google ustala z niego przybliżoną lokalizację, np. kraj), informacje o urządzeniu i systemie, dane o wyświetleniach i kliknięciach reklam oraz dane diagnostyczne. Google używa ich, żeby wyświetlać i mierzyć reklamy, ograniczać ich powtarzanie i wykrywać nadużycia. Blokujemy reklamy alkoholu, hazardu i serwisów randkowych. Aplikacja nie przekazuje do reklam niczego, co wpiszesz: nazw celów, notatek ani odhaczonych dni. Google przetwarza te dane jako osobny administrator, według własnej polityki prywatności ({g_privacy}). Więcej o tym, jak Google używa danych z aplikacji: {g_partners}."),
            ("Twoja zgoda", "W Europejskim Obszarze Gospodarczym, Wielkiej Brytanii i Szwajcarii aplikacja przy pierwszym uruchomieniu pokazuje okno zgody Google. Możesz zgodzić się na reklamy dopasowane do Ciebie albo odmówić. Jeśli odmówisz, nadal zobaczysz baner, ale z reklamami, które nie są dopasowane do Ciebie. Swój wybór zmienisz w każdej chwili w Ustawieniach aplikacji („Prywatność reklam”). Identyfikator reklamowy zresetujesz albo usuniesz w ustawieniach Androida."),
            ("Podstawa prawna", "Reklamy dopasowane do Ciebie i zapisywanie na urządzeniu informacji potrzebnych do reklam: Twoja zgoda (art. 6 ust. 1 lit. a RODO). Reklamy niedopasowane, ich pomiar i ochrona przed nadużyciami: nasz prawnie uzasadniony interes, czyli utrzymanie bezpłatnej aplikacji (art. 6 ust. 1 lit. f RODO)."),
            ("Kto dostaje dane i gdzie", "Dane reklamowe trafiają do Google Ireland Limited i innych firm z grupy Google, także w USA. Google przystąpiło do programu EU-US Data Privacy Framework. Jeśli wyrazisz zgodę, dane mogą trafić też do partnerów reklamowych Google wymienionych w oknie zgody. Sami nie przechowujemy danych reklamowych i nie mamy do nich dostępu. Google przechowuje je według swoich zasad ({g_retention})."),
            ("Mieszkańcy USA", "Jeśli mieszkasz w stanie USA z własnymi przepisami o prywatności (np. w Kalifornii), przekazanie danych do reklam dopasowanych do Ciebie może być według tych przepisów „sprzedażą” lub „udostępnianiem” danych. Możesz z tego zrezygnować w każdej chwili w Ustawieniach aplikacji („Prywatność reklam”). Z innymi prawami, które dają Ci te przepisy, pisz na {email}."),
            ("Kopia Androida", "Jeśli masz włączoną kopię zapasową na urządzeniu, Android kopiuje dane aplikacji na Twoje konto Google. Robi to w postaci zaszyfrowanej i na zasadach Google. My tej kopii nie widzimy. Możesz ją wyłączyć w ustawieniach urządzenia."),
            ("Eksport i import", "Plik z danymi zapisujesz sam, w wybranym przez siebie miejscu. Od tej chwili ten plik jest pod Twoją kontrolą."),
            ("Przypomnienia", "To powiadomienia planowane na urządzeniu. Nic nie jest wysyłane z zewnątrz ani na zewnątrz."),
            ("Google Play", "Pobranie aplikacji, oceny (także okno oceny w aplikacji) i raporty awarii obsługuje Google według własnej polityki prywatności. Od Google dostajemy zbiorcze statystyki i techniczne raporty awarii (model urządzenia, wersja Androida, miejsce błędu w kodzie). Nie ma w nich treści z aplikacji."),
            ("Linki do innych stron", "Strony pomocy, np. KCPU czy Find A Helpline, otwierają się w przeglądarce. Obowiązują tam ich zasady."),
            ("Dla kogo", "Aplikacja jest przeznaczona dla osób, które mają co najmniej 16 lat."),
            ("Usunięcie danych", "Odinstalowanie aplikacji usuwa dane z urządzenia. Kopię Androida usuniesz w ustawieniach konta Google, a pliki eksportu usuwasz samodzielnie. Identyfikator reklamowy zresetujesz albo usuniesz w ustawieniach Androida."),
            ("Twoje prawa", "Masz prawo dostępu do danych, ich sprostowania, usunięcia i ograniczenia przetwarzania, prawo sprzeciwu wobec przetwarzania opartego na prawnie uzasadnionym interesie oraz prawo wycofania zgody w każdej chwili (w Ustawieniach aplikacji), bez wpływu na to, co działo się wcześniej. Danych reklamowych nie widzimy, bo trafiają prosto do Google, więc w ich sprawie najszybciej pomoże Google ({g_privacy}). Z pytaniami do nas pisz na {email}. Masz też prawo złożyć skargę do Prezesa Urzędu Ochrony Danych Osobowych."),
            ("Zmiany", "Gdy zmienimy tę politykę, zaktualizujemy datę na górze strony, a o ważnych zmianach napiszemy w opisie aktualizacji w Google Play."),
        ],
    },
    "en": {
        "title": "OhMyHabits Privacy Policy",
        "effective": "Effective from",
        "sections": [
            ("In short", "Everything you enter in the app stays on your device. We have no server and no accounts, and we use no analytics. The only exception is the ad banner at the bottom of the screen. It is shown by Google AdMob, which collects technical data about your device to do so. Your goals and notes never go to ads."),
            ("Who publishes the app", "{contact}"),
            ("What the app stores", "Your goals, checked days, pauses, “my why”, tags, reminders, settings and uses of “I have an urge”. Some of this may be about your health, such as drinking or smoking. It is all stored in a database on your device, and we have no access to it."),
            ("Ads", "An ad banner from Google AdMob is shown at the bottom of the screen. Google’s ads software collects your device’s advertising ID, your IP address (from which Google works out your approximate location, such as your country), information about your device and system, data about ad views and clicks, and diagnostic data, and sends it to Google. Google uses it to show and measure ads, limit how often they repeat and detect abuse. We block ads for alcohol, gambling and dating. The app passes nothing you enter to ads: no goal names, notes or checked days. Google processes this data as a separate controller under its own privacy policy ({g_privacy}). More on how Google uses data from apps: {g_partners}."),
            ("Your consent", "In the European Economic Area, the UK and Switzerland, the app shows Google’s consent window the first time you open it. You can agree to ads tailored to you or say no. If you say no, you still see the banner, but with ads that are not tailored to you. You can change your choice at any time in the app’s Settings (“Ad privacy”). You can reset or delete your advertising ID in Android settings."),
            ("Legal basis", "Ads tailored to you, and storing on your device the information needed for ads: your consent (Article 6(1)(a) GDPR). Ads that are not tailored, their measurement and protection against abuse: our legitimate interest in keeping the app free (Article 6(1)(f) GDPR)."),
            ("Who gets the data and where", "Ad data goes to Google Ireland Limited and other Google companies, including in the United States. Google takes part in the EU-US Data Privacy Framework. If you consent, data may also go to Google’s ad partners listed in the consent window. We don’t store ad data ourselves and have no access to it. Google keeps it under its own rules ({g_retention})."),
            ("US residents", "If you live in a US state with its own privacy law (such as California), passing data on for ads tailored to you may count as “selling” or “sharing” it under that law. You can opt out at any time in the app’s Settings (“Ad privacy”). For the other rights your state’s law gives you, write to {email}."),
            ("Android backup", "If backup is turned on on your device, Android copies the app’s data to your Google account. The copy is encrypted and handled under Google’s terms. We can’t see it. You can turn it off in your device’s settings."),
            ("Export and import", "You save the data file yourself, wherever you choose. From then on, the file is in your hands."),
            ("Reminders", "Reminders are notifications scheduled on your device. Nothing is sent to or from anywhere else."),
            ("Google Play", "Downloads, ratings (including the rating window in the app) and crash reports are handled by Google under its own privacy policy. Google gives us aggregate statistics and technical crash reports (device model, Android version, where in the code the error happened). They contain nothing you entered in the app."),
            ("Links to other sites", "Help pages, such as Find A Helpline, open in your browser. Their own rules apply there."),
            ("Who it’s for", "The app is meant for people aged 16 and over."),
            ("Deleting your data", "Uninstalling the app deletes its data from your device. You can delete the Android backup in your Google account settings, and you delete export files yourself. You can reset or delete your advertising ID in Android settings."),
            ("Your rights", "You have the right to access, correct and delete your data, to restrict its processing, to object to processing based on legitimate interest, and to withdraw your consent at any time (in the app’s Settings) without affecting what happened before. We can’t see ad data because it goes straight to Google, so Google can help with it fastest ({g_privacy}). If you have questions for us, write to {email}. You also have the right to lodge a complaint with a data protection authority: in Poland, the President of the Personal Data Protection Office (UODO), or the authority in the country where you live."),
            ("Changes", "When we change this policy, we update the date at the top of the page, and we describe important changes in the update notes on Google Play."),
        ],
    },
    "de": {
        "title": "Datenschutzerklärung von OhMyHabits",
        "effective": "Gültig ab",
        "sections": [
            ("Kurz gesagt", "Alles, was du in der App eingibst, bleibt auf deinem Gerät. Wir haben keinen Server und keine Konten und nutzen keine Analyse-Tools. Die einzige Ausnahme ist das Werbebanner unten auf dem Bildschirm. Es wird von Google AdMob angezeigt, das dafür technische Daten über dein Gerät erhebt. Deine Ziele und Notizen gelangen nie in die Werbung."),
            ("Wer die App anbietet", "{contact}"),
            ("Was die App speichert", "Deine Ziele, abgehakten Tage, Pausen, „mein Warum“, Labels, Erinnerungen, Einstellungen und Nutzungen von „Ich habe Verlangen“. Einiges davon kann deine Gesundheit betreffen, etwa Alkohol oder Rauchen. Alles ist in einer Datenbank auf deinem Gerät gespeichert, und wir haben keinen Zugriff darauf."),
            ("Werbung", "Unten auf dem Bildschirm wird ein Werbebanner von Google AdMob angezeigt. Die Werbesoftware von Google erhebt die Werbe-ID deines Geräts, deine IP-Adresse (daraus ermittelt Google deinen ungefähren Standort, etwa das Land), Informationen über Gerät und System, Daten zu Anzeigenaufrufen und -klicks sowie Diagnosedaten und sendet sie an Google. Google nutzt sie, um Anzeigen auszuliefern und zu messen, ihre Wiederholung zu begrenzen und Missbrauch zu erkennen. Wir blockieren Werbung für Alkohol, Glücksspiel und Dating. Die App gibt nichts, was du eingibst, an die Werbung weiter: keine Namen von Zielen, keine Notizen, keine abgehakten Tage. Google verarbeitet diese Daten als eigener Verantwortlicher nach seiner eigenen Datenschutzerklärung ({g_privacy}). Mehr darüber, wie Google Daten aus Apps nutzt: {g_partners}."),
            ("Deine Einwilligung", "Im Europäischen Wirtschaftsraum, im Vereinigten Königreich und in der Schweiz zeigt die App beim ersten Start das Einwilligungsfenster von Google. Du kannst personalisierter Werbung zustimmen oder ablehnen. Wenn du ablehnst, siehst du weiterhin das Banner, aber mit Werbung, die nicht auf dich zugeschnitten ist. Deine Wahl kannst du jederzeit in den Einstellungen der App ändern („Datenschutz bei Werbung“). Die Werbe-ID setzt du in den Android-Einstellungen zurück oder löschst sie dort."),
            ("Rechtsgrundlage", "Personalisierte Werbung und das Speichern der dafür nötigen Informationen auf deinem Gerät: deine Einwilligung (Art. 6 Abs. 1 lit. a DSGVO). Nicht personalisierte Werbung, ihre Messung und der Schutz vor Missbrauch: unser berechtigtes Interesse, die App kostenlos anzubieten (Art. 6 Abs. 1 lit. f DSGVO)."),
            ("Wer die Daten erhält und wo", "Werbedaten gehen an Google Ireland Limited und andere Unternehmen der Google-Gruppe, auch in den USA. Google nimmt am EU-US Data Privacy Framework teil. Wenn du einwilligst, können Daten auch an die Werbepartner von Google gehen, die im Einwilligungsfenster aufgeführt sind. Wir speichern selbst keine Werbedaten und haben keinen Zugriff darauf. Google bewahrt sie nach seinen eigenen Regeln auf ({g_retention})."),
            ("Wohnsitz in den USA", "Wenn du in einem US-Bundesstaat mit eigenem Datenschutzgesetz lebst (etwa in Kalifornien), kann die Weitergabe von Daten für personalisierte Werbung dort als „Verkauf“ oder „Weitergabe“ gelten. Du kannst dem jederzeit in den Einstellungen der App widersprechen („Datenschutz bei Werbung“). Für die weiteren Rechte nach dem Gesetz deines Bundesstaats schreib an {email}."),
            ("Android-Sicherung", "Wenn die Sicherung auf deinem Gerät eingeschaltet ist, kopiert Android die Daten der App in dein Google-Konto. Die Kopie ist verschlüsselt und unterliegt den Bedingungen von Google. Wir können sie nicht sehen. Du kannst sie in den Einstellungen deines Geräts ausschalten."),
            ("Export und Import", "Die Datei mit deinen Daten speicherst du selbst, an einem Ort deiner Wahl. Ab dann liegt sie in deiner Hand."),
            ("Erinnerungen", "Erinnerungen sind Benachrichtigungen, die auf deinem Gerät geplant werden. Nichts wird nach außen oder von außen gesendet."),
            ("Google Play", "Downloads, Bewertungen (auch das Bewertungsfenster in der App) und Absturzberichte verarbeitet Google nach seiner eigenen Datenschutzerklärung. Von Google erhalten wir zusammengefasste Statistiken und technische Absturzberichte (Gerätemodell, Android-Version, Stelle des Fehlers im Code). Sie enthalten nichts, was du in der App eingegeben hast."),
            ("Links zu anderen Seiten", "Hilfeseiten, etwa Find A Helpline, öffnen sich in deinem Browser. Dort gelten deren eigene Regeln."),
            ("Für wen", "Die App ist für Menschen ab 16 Jahren gedacht."),
            ("Daten löschen", "Wenn du die App deinstallierst, werden ihre Daten von deinem Gerät gelöscht. Die Android-Sicherung löschst du in den Einstellungen deines Google-Kontos, Exportdateien löschst du selbst. Die Werbe-ID setzt du in den Android-Einstellungen zurück oder löschst sie dort."),
            ("Deine Rechte", "Du hast das Recht auf Auskunft, Berichtigung, Löschung und Einschränkung der Verarbeitung, das Recht, der Verarbeitung auf Grundlage des berechtigten Interesses zu widersprechen, und das Recht, deine Einwilligung jederzeit zu widerrufen (in den Einstellungen der App), ohne dass dies die frühere Verarbeitung berührt. Werbedaten sehen wir nicht, weil sie direkt an Google gehen. Dabei hilft dir Google am schnellsten ({g_privacy}). Bei Fragen an uns schreib an {email}. Du hast außerdem das Recht, dich bei einer Datenschutzaufsichtsbehörde zu beschweren: in Polen beim Präsidenten des Amtes für den Schutz personenbezogener Daten (UODO) oder bei der Behörde in deinem Land."),
            ("Änderungen", "Wenn wir diese Erklärung ändern, aktualisieren wir das Datum oben auf der Seite. Über wichtige Änderungen informieren wir in den Update-Hinweisen bei Google Play."),
        ],
    },
    "es": {
        "title": "Política de privacidad de OhMyHabits",
        "effective": "En vigor desde el",
        "sections": [
            ("En resumen", "Todo lo que escribes en la app se queda en tu dispositivo. No tenemos servidor ni cuentas y no usamos analítica. La única excepción es el banner de anuncios en la parte inferior de la pantalla. Lo muestra Google AdMob, que para ello recoge datos técnicos de tu dispositivo. Tus metas y notas nunca llegan a los anuncios."),
            ("Quién publica la app", "{contact}"),
            ("Qué guarda la app", "Tus metas, días marcados, pausas, «mi porqué», etiquetas, recordatorios, ajustes y usos de «Tengo ganas». Parte de esta información puede referirse a tu salud, por ejemplo al alcohol o al tabaco. Todo se guarda en una base de datos en tu dispositivo y no tenemos acceso a ella."),
            ("Anuncios", "En la parte inferior de la pantalla aparece un banner de Google AdMob. El software de anuncios de Google recoge y envía a Google el identificador de publicidad del dispositivo, tu dirección IP (con ella Google calcula tu ubicación aproximada, por ejemplo el país), información sobre el dispositivo y el sistema, datos sobre visualizaciones y clics en anuncios y datos de diagnóstico. Google los usa para mostrar y medir anuncios, limitar cuántas veces se repiten y detectar abusos. Bloqueamos los anuncios de alcohol, juegos de azar y citas. La app no pasa a los anuncios nada de lo que escribes: ni nombres de metas, ni notas, ni días marcados. Google trata estos datos como responsable independiente, según su propia política de privacidad ({g_privacy}). Más sobre cómo usa Google los datos de las apps: {g_partners}."),
            ("Tu consentimiento", "En el Espacio Económico Europeo, el Reino Unido y Suiza, la app muestra la ventana de consentimiento de Google la primera vez que la abres. Puedes aceptar anuncios personalizados o rechazarlos. Si los rechazas, seguirás viendo el banner, pero con anuncios no personalizados. Puedes cambiar tu elección en cualquier momento en los Ajustes de la app («Privacidad de anuncios»). El identificador de publicidad lo restableces o eliminas en los ajustes de Android."),
            ("Base jurídica", "Anuncios personalizados y guardar en tu dispositivo la información necesaria para los anuncios: tu consentimiento (art. 6.1.a del RGPD). Anuncios no personalizados, su medición y la protección contra abusos: nuestro interés legítimo en mantener la app gratuita (art. 6.1.f del RGPD)."),
            ("Quién recibe los datos y dónde", "Los datos de anuncios llegan a Google Ireland Limited y a otras empresas del grupo Google, también en Estados Unidos. Google participa en el Marco de Privacidad de Datos UE-EE. UU. Si das tu consentimiento, los datos también pueden llegar a los socios publicitarios de Google que aparecen en la ventana de consentimiento. Nosotros no guardamos datos de anuncios ni tenemos acceso a ellos. Google los conserva según sus propias normas ({g_retention})."),
            ("Residentes en EE. UU.", "Si vives en un estado de EE. UU. con su propia ley de privacidad (por ejemplo, California), pasar datos para anuncios personalizados puede considerarse «venta» o «cesión» de datos según esa ley. Puedes oponerte en cualquier momento en los Ajustes de la app («Privacidad de anuncios»). Para los demás derechos que te da la ley de tu estado, escribe a {email}."),
            ("Copia de Android", "Si tienes activada la copia de seguridad en tu dispositivo, Android copia los datos de la app en tu cuenta de Google. La copia está cifrada y se rige por las condiciones de Google. Nosotros no podemos verla. Puedes desactivarla en los ajustes del dispositivo."),
            ("Exportar e importar", "El archivo con tus datos lo guardas tú, donde quieras. A partir de ese momento está en tus manos."),
            ("Recordatorios", "Son notificaciones programadas en tu dispositivo. No se envía nada ni desde fuera ni hacia fuera."),
            ("Google Play", "Las descargas, las valoraciones (también la ventana de valoración dentro de la app) y los informes de fallos los gestiona Google según su propia política de privacidad. De Google recibimos estadísticas agregadas e informes técnicos de fallos (modelo del dispositivo, versión de Android, lugar del error en el código). No contienen nada de lo que escribes en la app."),
            ("Enlaces a otras páginas", "Las páginas de ayuda, como Find A Helpline, se abren en tu navegador. Allí se aplican sus propias normas."),
            ("Para quién es", "La app está pensada para personas de 16 años o más."),
            ("Borrar tus datos", "Al desinstalar la app se borran sus datos del dispositivo. La copia de Android la borras en los ajustes de tu cuenta de Google, y los archivos exportados los borras tú. El identificador de publicidad lo restableces o eliminas en los ajustes de Android."),
            ("Tus derechos", "Tienes derecho a acceder a tus datos, rectificarlos, suprimirlos y limitar su tratamiento, a oponerte al tratamiento basado en el interés legítimo y a retirar tu consentimiento en cualquier momento (en los Ajustes de la app), sin que ello afecte a lo ocurrido antes. No vemos los datos de anuncios porque van directamente a Google, así que quien mejor puede ayudarte con ellos es Google ({g_privacy}). Si tienes preguntas para nosotros, escribe a {email}. También tienes derecho a presentar una reclamación ante una autoridad de protección de datos: en Polonia, el Presidente de la Oficina de Protección de Datos Personales (UODO), o la autoridad de tu país."),
            ("Cambios", "Cuando cambiemos esta política, actualizaremos la fecha de arriba y contaremos los cambios importantes en las notas de la actualización en Google Play."),
        ],
    },
    "fr": {
        "title": "Politique de confidentialité d’OhMyHabits",
        "effective": "En vigueur depuis le",
        "sections": [
            ("En bref", "Tout ce que tu saisis dans l’appli reste sur ton appareil. Nous n’avons ni serveur ni comptes, et nous n’utilisons pas d’outils d’analyse. La seule exception est la bannière publicitaire en bas de l’écran. Elle est affichée par Google AdMob, qui collecte pour cela des données techniques sur ton appareil. Tes objectifs et tes notes n’arrivent jamais dans les publicités."),
            ("Qui publie l’appli", "{contact}"),
            ("Ce que l’appli enregistre", "Tes objectifs, jours cochés, pauses, « mon pourquoi », étiquettes, rappels, réglages et utilisations de « J’ai envie ». Une partie de ces informations peut concerner ta santé, par exemple l’alcool ou le tabac. Tout est enregistré dans une base de données sur ton appareil, et nous n’y avons pas accès."),
            ("Publicités", "Une bannière Google AdMob s’affiche en bas de l’écran. Le logiciel publicitaire de Google collecte et envoie à Google l’identifiant publicitaire de ton appareil, ton adresse IP (Google en déduit ta position approximative, par exemple ton pays), des informations sur l’appareil et le système, des données sur les affichages et les clics des publicités, et des données de diagnostic. Google les utilise pour afficher et mesurer les publicités, limiter leur répétition et détecter les abus. Nous bloquons les publicités pour l’alcool, les jeux d’argent et les rencontres. L’appli ne transmet aux publicités rien de ce que tu saisis : ni noms d’objectifs, ni notes, ni jours cochés. Google traite ces données en tant que responsable distinct, selon sa propre politique de confidentialité ({g_privacy}). Pour en savoir plus sur la façon dont Google utilise les données des applis : {g_partners}."),
            ("Ton consentement", "Dans l’Espace économique européen, au Royaume-Uni et en Suisse, l’appli affiche la fenêtre de consentement de Google à la première ouverture. Tu peux accepter les publicités personnalisées ou refuser. Si tu refuses, tu vois toujours la bannière, mais avec des publicités non personnalisées. Tu peux changer ton choix à tout moment dans les Réglages de l’appli (« Confidentialité des publicités »). L’identifiant publicitaire se réinitialise ou se supprime dans les réglages d’Android."),
            ("Base légale", "Publicités personnalisées et enregistrement sur ton appareil des informations nécessaires aux publicités : ton consentement (art. 6, paragraphe 1, point a du RGPD). Publicités non personnalisées, leur mesure et la protection contre les abus : notre intérêt légitime à garder l’appli gratuite (art. 6, paragraphe 1, point f du RGPD)."),
            ("Qui reçoit les données et où", "Les données publicitaires vont à Google Ireland Limited et à d’autres sociétés du groupe Google, y compris aux États-Unis. Google participe au cadre de protection des données UE-États-Unis (Data Privacy Framework). Si tu donnes ton consentement, les données peuvent aussi aller aux partenaires publicitaires de Google listés dans la fenêtre de consentement. Nous ne conservons pas nous-mêmes de données publicitaires et n’y avons pas accès. Google les conserve selon ses propres règles ({g_retention})."),
            ("Résidents des États-Unis", "Si tu vis dans un État américain doté de sa propre loi sur la vie privée (par exemple la Californie), transmettre des données pour des publicités personnalisées peut y être considéré comme une « vente » ou un « partage » de données. Tu peux t’y opposer à tout moment dans les Réglages de l’appli (« Confidentialité des publicités »). Pour les autres droits que te donne la loi de ton État, écris à {email}."),
            ("Sauvegarde Android", "Si la sauvegarde est activée sur ton appareil, Android copie les données de l’appli sur ton compte Google. La copie est chiffrée et soumise aux conditions de Google. Nous ne pouvons pas la voir. Tu peux la désactiver dans les réglages de l’appareil."),
            ("Export et import", "Le fichier de données, c’est toi qui l’enregistres, où tu veux. À partir de là, il est entre tes mains."),
            ("Rappels", "Les rappels sont des notifications programmées sur ton appareil. Rien n’est envoyé vers l’extérieur ni reçu de l’extérieur."),
            ("Google Play", "Les téléchargements, les notes (y compris la fenêtre de notation dans l’appli) et les rapports de plantage sont gérés par Google selon sa propre politique de confidentialité. Google nous transmet des statistiques globales et des rapports techniques de plantage (modèle de l’appareil, version d’Android, endroit de l’erreur dans le code). Ils ne contiennent rien de ce que tu saisis dans l’appli."),
            ("Liens vers d’autres sites", "Les pages d’aide, comme Alcool Info Service ou Find A Helpline, s’ouvrent dans ton navigateur. Leurs propres règles s’y appliquent."),
            ("Pour qui", "L’appli est destinée aux personnes de 16 ans et plus."),
            ("Supprimer tes données", "Désinstaller l’appli supprime ses données de ton appareil. La sauvegarde Android se supprime dans les réglages de ton compte Google, et les fichiers exportés, c’est toi qui les supprimes. L’identifiant publicitaire se réinitialise ou se supprime dans les réglages d’Android."),
            ("Tes droits", "Tu as le droit d’accéder à tes données, de les rectifier, de les supprimer et d’en limiter le traitement, le droit de t’opposer au traitement fondé sur l’intérêt légitime et le droit de retirer ton consentement à tout moment (dans les Réglages de l’appli), sans effet sur ce qui s’est passé avant. Nous ne voyons pas les données publicitaires, car elles vont directement à Google : c’est Google qui pourra t’aider le plus vite ({g_privacy}). Pour toute question à notre intention, écris à {email}. Tu as aussi le droit d’introduire une réclamation auprès d’une autorité de protection des données : en Pologne, le Président de l’Office de protection des données personnelles (UODO), ou l’autorité de ton pays (en France, la CNIL)."),
            ("Modifications", "Quand nous modifions cette politique, nous mettons à jour la date en haut de la page, et nous signalons les changements importants dans les notes de mise à jour sur Google Play."),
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


# Google pages the policy links to, shown as their address ({g_privacy} etc. in the texts).
GOOGLE_PAGES = {
    "g_privacy": "privacy",
    "g_partners": "technologies/partner-sites",
    "g_retention": "technologies/retention",
}


def google_link(page: str, lang: str) -> str:
    return f'<a href="https://policies.google.com/{page}?hl={lang}">policies.google.com/{page}</a>'


def policy_path(lang: str) -> str:
    return "/ohmyhabits/privacy/" if lang == "en" else f"/ohmyhabits/privacy/{lang}/"


def policy_page(lang: str) -> str:
    p = POLICY[lang]
    email = DEV["email"]
    mail = f'<a href="mailto:{email}">{email}</a>'
    sections = []
    for heading, text in p["sections"]:
        html = escape(text).replace("{contact}", contact(lang)).replace("{email}", mail)
        for key, page in GOOGLE_PAGES.items():
            html = html.replace("{" + key + "}", google_link(page, lang))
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
