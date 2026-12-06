# Alle Sprechtexte von Taxi Imperium. Daraus entstehen lines.json (für das ElevenLabs-Skript)
# und der Textblock im Spiel. Jede Zeile bekommt eine feste ID, z. B. oma_hi_03.

L = {}

L['oma'] = {
 'hi': ['Grüß Gott! Fahren Sie mich bitte dorthin, aber schön gemütlich, ja?',
        'Ach, wie nett, ein Taxi! Hier ist die Adresse, junger Mann.',
        'Guten Tag. Ich hab nicht viel Zeit, aber rasen müssen Sie auch nicht.',
        'Endlich! Ich stehe hier schon eine Ewigkeit. Bitte zu dieser Adresse.',
        'Hallo, mein Lieber. Ich setze mich hinten hin, da ist es sicherer.',
        'Grüß Gott. Mein Enkel hat gesagt, Taxi ist praktischer als Bus. Mal sehen.',
        'So, die Tasche nehme ich mit nach hinten. Da drin sind Eier.',
        'Ach, Sie sind aber jung! Haben Sie überhaupt schon einen Führerschein?'],
 'fast': ['Junger Mann, das ist keine Rennbahn!', 'Nicht so schnell, mir wird ganz schwindelig!',
          'Langsam! Ich will heute noch Kuchen essen!', 'Um Himmels willen, bremsen Sie doch mal!',
          'So schnell ist mein Mann nicht mal gefahren, als ich die Wehen hatte!', 'Ich sehe die Häuser nur noch vorbeifliegen!'],
 'brake': ['Huch! Mein Hut!', 'Ojemine, meine Eier!', 'Na hören Sie mal!', 'Mein Gebiss!', 'Vorsicht, ich bin aus Porzellan!', 'Uff! Das war knapp.'],
 'crash': ['Ach du lieber Himmel!', 'Das erzähle ich Ihrer Mutter!', 'Mein Herz! Mein armes Herz!',
           'Haben Sie das Auto nicht gesehen?', 'Ich steige gleich aus, das sage ich Ihnen!', 'Na, das gibt aber eine Beule.'],
 'drift': ['Heilige Mutter Gottes!', 'Wir fahren ja seitwärts!', 'Was machen Sie denn da? Das ist doch kein Karussell!',
           'Mir ist ganz schlecht.', 'Das hab ich zuletzt auf dem Volksfest erlebt.'],
 'like': ['Ach, das ist mein Lied! Lauter, bitte!', 'Herrlich, das hab ich auf meiner Hochzeit getanzt.',
          'Das ist schöne Musik. Nicht so ein Gedudel.', 'Da wird einem gleich warm ums Herz.', 'Lassen Sie das an, bitte.'],
 'hate': ['Was ist das für ein Krach? Machen Sie das aus!', 'Davon kriege ich Kopfschmerzen.',
          'Ist das Musik oder ist der Motor kaputt?', 'Bitte etwas anderes, das hält ja keiner aus.', 'Junger Mann, das ist doch keine Musik.'],
 'happy': ['Sie fahren aber schön, junger Mann.', 'So eine angenehme Fahrt hatte ich lange nicht.',
           'Ihre Mutter kann stolz auf Sie sein.', 'Sie bekommen nachher ein Bonbon.', 'Das ist ja wie im Fernsehsessel hier.',
           'Sie sind viel besser als der Busfahrer.'],
 'slow': ['Wir kommen schon noch an. Keine Eile.', 'Nanu, sind wir schon da? Nein? Na gut.', 'Ich hab Zeit, ich bin in Rente.',
          'Sie fahren ja wie mein Mann. Gott hab ihn selig.', 'Die Uhr tickt, aber ich bin geduldig.', 'Hoffentlich ist der Kuchen nicht schon weg.'],
 'bye': ['Hier, und der Rest ist für Sie. Kaufen Sie sich was Schönes.', 'Danke, mein Lieber. Passen Sie gut auf sich auf.',
         'So, da wären wir. Grüßen Sie Ihre Mutter.', 'Vielen Dank! Sie waren sehr freundlich.', 'Stimmt so. Und essen Sie mal was Ordentliches.',
         'Danke schön. Ich ruf Sie wieder an.'],
 'bad': ['Na, das war ja eine Zumutung.', 'Ich fahre nächstes Mal wieder Bus.', 'Trinkgeld gibt es heute keins.', 'Ihnen sollte man den Führerschein wegnehmen.',
         'Ich beschwere mich bei Ihrer Zentrale.'],
 'muse': ['Früher war hier alles Wiese.', 'Mein Enkel will auch Taxifahrer werden. Oder Influencer, was immer das ist.',
          'Haben Sie schon gegessen? Sie sehen so blass aus.', 'Der Bäcker an der Ecke war früher viel besser.',
          'Ich war heute schon beim Arzt, auf dem Markt und bei der Post. Sie sind meine letzte Station.',
          'Mein Mann ist auch Taxi gefahren. Zweiunddreißig Jahre lang.'],
 'chat0': ['Ach, das Wetter ist ja wieder launisch. Mein Knie hat es schon gestern gewusst.',
           'Ich besuche heute meine Schwester. Wir streiten uns seit fünfzig Jahren und lieben uns trotzdem.',
           'Wissen Sie, das Schönste im Alter ist, dass man sagen darf, was man denkt.',
           'Mein Enkel schreibt mir jetzt immer mit so kleinen Bildchen. Ich verstehe kein Wort.'],
 'chat1': ['Spielen Sie doch Schlager, da wird einem warm ums Herz.', 'Am liebsten hab ich die alten Lieder. Die neuen sind so laut.',
           'Musik ist schön, aber bitte nicht so laut, ja?', 'Früher haben wir noch richtig getanzt. Mit Anfassen!'],
 'chat2': ['In der Altstadt gibt es die beste Bäckerei. Bäckerei Krume, merken Sie sich das!',
           'Gehen Sie mal ins Stadtmuseum. Da hängt ein Foto von mir als junges Mädchen.',
           'Am Marktplatz gibt es samstags frische Erdbeeren. Aber früh kommen!',
           'Der Uhrturm geht seit Jahren falsch. Keiner traut sich, ihn zu reparieren.'],
}

L['boss'] = {
 'hi': ['Zur Adresse hier. Ich habe in zwölf Minuten ein Meeting. Los!', 'Schnell. Geld spielt keine Rolle.',
        'Taxi! Endlich. Fahren Sie, ich erkläre unterwegs nichts.', 'Guten Tag. Ich bin spät dran, also bitte keine Umwege.',
        'Einsteigen, anschnallen, losfahren. In dieser Reihenfolge, aber zügig.', 'Ich zahle doppelt, wenn wir pünktlich sind.',
        'Bitte direkt hin. Ich habe einen Termin mit dem Vorstand.', 'Fahren Sie einfach. Ich telefoniere.'],
 'fast': ['Gut so, Gas geben!', 'Genau so. Zeit ist Geld.', 'Endlich mal jemand, der fahren kann.', 'Weiter so, die Ampel schaffen wir noch.',
          'Sehr gut. Ich mag Leute, die liefern.', 'Ja! So fährt ein Profi.'],
 'brake': ['Hey! Mein Kaffee!', 'Vorsicht, mein Laptop!', 'Was soll das denn?', 'Mein Hemd! Das war frisch gebügelt.', 'Na bravo.', 'Geht das auch weicher?'],
 'crash': ['Wenn mein Anzug was abbekommt, verklage ich Sie!', 'Sind Sie wahnsinnig?', 'Das ist ein Firmenwagen, oder? Hoffentlich.',
           'Ich habe gleich eine Präsentation, und jetzt das!', 'Das zahlt Ihre Versicherung, nicht ich.', 'Unglaublich. Einfach unglaublich.'],
 'drift': ['Sind wir hier im Actionfilm?', 'Interessanter Fahrstil. Sehr riskant.', 'Das notiere ich mir für meine Bewertung.',
           'Okay, das war beeindruckend. Aber lassen Sie das.', 'Ich habe Aktien in Reifen. Machen Sie ruhig weiter.'],
 'like': ['Endlich Ruhe. Danke.', 'Gut. So kann ich nachdenken.', 'Perfekt, so kann ich telefonieren.', 'Stille ist das teuerste Gut der Welt.',
          'Danke. Sie verstehen das Geschäft.'],
 'hate': ['Machen Sie das bitte aus, ich muss telefonieren.', 'Das stört. Ausmachen.', 'Ich zahle nicht für Lärm.',
          'Wer hört denn so was freiwillig?', 'Bitte leiser. Viel leiser. Am besten aus.'],
 'happy': ['Sie sind gut. Haben Sie eine Visitenkarte?', 'Effizient. Das gefällt mir.', 'Sie würden in meiner Firma Karriere machen.',
           'Sehr professionell. Ich empfehle Sie weiter.', 'So stelle ich mir Service vor.', 'Ich ändere meine Meinung über Taxis.'],
 'slow': ['Geht das auch schneller? Zeit ist Geld!', 'Ich zahle nicht fürs Rumstehen!', 'Mein Meeting fängt ohne mich an.',
          'Fahren Sie Ihre Oma spazieren oder mich?', 'Jede Minute kostet mich ein Vermögen.', 'Ich hätte laufen sollen.'],
 'bye': ['Stimmt so. Gute Arbeit.', 'Hier. Die Quittung brauche ich nicht.', 'Danke. Pünktlich, so muss das sein.',
         'Behalten Sie den Rest.', 'Gut gefahren. Bis zum nächsten Mal.', 'Danke. Ich muss rennen.'],
 'bad': ['Unfassbar. Das gibt eine Beschwerde.', 'Das war das letzte Mal.', 'Ich buche ab jetzt nur noch Limousinen.',
         'Ihren Namen merke ich mir.', 'Kein Trinkgeld. Und keine Empfehlung.'],
 'muse': ['Ja, ich bin gleich da. Nein, fangen Sie nicht ohne mich an.', 'Die Zahlen für das dritte Quartal sind eine Katastrophe.',
          'Wissen Sie, was ich in einer Stunde verdiene? Lieber nicht.', 'Ich habe seit drei Tagen nicht richtig geschlafen.',
          'Hallo? Hallo? Das Netz hier ist eine Zumutung.', 'Die Neustadt gehört bald zur Hälfte meiner Firma.'],
 'chat0': ['Smalltalk? Ich bezahle Sie fürs Fahren, nicht fürs Reden.', 'Das Wetter ist mir egal, ich sitze den ganzen Tag im Büro.',
           'Wie läuft das Geschäft? Taxi ist doch ein sterbender Markt, oder?', 'Kurz gesagt: viel Arbeit, wenig Urlaub, gutes Gehalt.'],
 'chat1': ['Musik? Am liebsten gar keine.', 'Wenn schon Musik, dann etwas Ruhiges.', 'Ich höre nur Wirtschaftsnachrichten.',
           'Machen Sie, was Sie wollen, solange ich telefonieren kann.'],
 'chat2': ['Die Sky Lounge oben im Bankenturm. Teuer, aber jeden Cent wert.', 'Investieren Sie in Immobilien am Hafen. Das ist mein Tipp.',
           'Gehen Sie nie in die Kongresshalle, wenn dort eine Messe ist.', 'Das Restaurant im Rathaus ist überbewertet. Sagen Sie es nicht weiter.'],
}

L['kev'] = {
 'hi': ['Yo! Da hin, Digga! Und gib Gas!', 'Ey Taxi! Da lang, aber mit Stil!', 'Moin, Bruder! Fahr los, ich bin spät dran!',
        'Ey, geiles Taxi. Haste Musik? Los gehts!', 'Bruder, bring mich hin, aber nicht wie ein Rentner!',
        'Yo, Chef! Volle Kanne zur Adresse, okay?', 'Na, alles klar? Ich zeig dir den Weg, aber du bist eh der Profi.',
        'Taxi! Sehr gut. Mein Akku ist leer und mein Bus ist weg.'],
 'fast': ['JAAA! Volle Kanne!', 'Schneller, Bruder, schneller!', 'Das ist krass! Weiter so!', 'Ey, wie im Videospiel!',
          'Gib ihm! Gib ihm!', 'Bruder, du bist ein Tier!'],
 'brake': ['Uuuh, krass!', 'Boah, Bremse des Todes!', 'Ey, mein Handy ist runtergefallen!', 'Whoa, Schleudertrauma!', 'Alter, nice!', 'Okay, okay!'],
 'crash': ['Boah, Alter! Das war krass!', 'Ey, das filmt doch hoffentlich keiner!', 'Bruder, was war das?',
           'Ich glaub, das gibt Ärger.', 'Haha, Stoßstange ade!', 'Uff, das hat gerummst!'],
 'drift': ['Was für ein Drift! Ehrenmann!', 'Bruder! Das muss ich posten!', 'Seitwärts, Alter! Wie in Tokio!',
           'Noch mal! Noch mal!', 'Du bist kein Taxifahrer, du bist ein Rennfahrer!'],
 'like': ['DAS ist mein Track! Aufdrehen!', 'Ey, lauter, Bruder!', 'Der Beat ist krank!', 'Ja, genau das! Lass laufen!',
          'Bruder, du hast Geschmack!'],
 'hate': ['Was ist das für Opa-Musik? Mach was anderes!', 'Ey, bitte nicht. Echt nicht.', 'Bruder, damit schläft man ein.',
          'Das ist nicht dein Ernst, oder?', 'Mach weg, mach weg, mach weg!'],
 'happy': ['Bester Taxifahrer der Stadt, ich schwör!', 'Du bist ein Ehrenmann, Bruder.', 'Ich nehm nur noch dich!',
           'Bruder, wir sollten zusammen ein Auto tunen.', 'Fünf Sterne, Digga. Mindestens.', 'Das ist der beste Tag seit langem.'],
 'slow': ['Fährst du oder schläfst du?', 'Ey, meine Oma fährt schneller!', 'Bruder, das Gaspedal ist rechts.',
          'Ich werd hier noch alt.', 'Läuft das Ding mit Batterie oder was?', 'Komm schon, bisschen Action!'],
 'bye': ['Hier, Bruder, Rest ist für dich!', 'Danke, Digga! Bis zum nächsten Mal!', 'Ehrenmann! Stimmt so!',
         'Bruder, du bist der Beste. Ciao!', 'Geile Fahrt! Ich folg dir jetzt.', 'Yo, danke! Wir sehen uns!'],
 'bad': ['Voll lame, Digga.', 'Nee, Bruder. Das war nix.', 'Ein Stern. Und der ist geschenkt.', 'Nächstes Mal nehm ich den Roller.',
         'Cringe, Alter. Richtig cringe.'],
 'muse': ['Ich geh heute feiern, Club Velvet. Kommste mit?', 'Mein Kumpel hat ein Auto mit Unterbodenbeleuchtung. Krass, oder?',
          'Ey, kennst du den Imbiss Zum Dicken? Beste Currywurst der Stadt.', 'Ich mach bald meinen Führerschein. Dann fahr ich selber.',
          'Wie viel verdient man so als Taxifahrer? Frag für einen Freund.', 'Bruder, die Stadt ist nachts viel geiler.'],
 'chat0': ['Läuft, Bruder! Heute ist Freitag, und ich hab Geld.', 'Ich chill eigentlich nur. Und zocke. Und chill.',
           'Meine Ex hat mir gerade geschrieben. Ich antworte nicht. Oder doch?', 'Bruder, du bist echt entspannt für einen Taxifahrer.'],
 'chat1': ['Techno, Bruder! Oder Rock. Hauptsache laut!', 'Alles mit Bass ist gut.', 'Schlager geht gar nicht, ich schwör.',
           'Dreh auf, bis die Scheiben wackeln!'],
 'chat2': ['Im Kiez gibts den Imbiss Zum Dicken. Beste Currywurst.', 'Spielhalle Jackpot, Bruder. Da hab ich mal fünfzig Euro gewonnen.',
           'Club Velvet am Freitag. Danach weißt du nicht mehr, wie du heißt.', 'Am Hafen kannst du nachts gut rumfahren. Keiner da.'],
}

L['tour'] = {
 'hi': ['Hello! To this address, please! Äh, bitte!', 'Oh, a taxi! Wonderful! This address, ja?', 'Good afternoon! I have the address on my phone, look!',
        'Hello there! I hope you speak a little English?', 'Taxi! Lovely! My first taxi in Brückstadt!', 'Hi! Is this the right taxi? Yes? Brilliant!',
        'Hello! Please take me here. Danke schön!', 'Oh, hello! My wife is waiting, so not too slow, please.'],
 'fast': ['Oh my god, slow down, please!', 'Is there no speed limit here?', 'Goodness, this is faster than the Autobahn!',
          'Please, I have a weak heart!', 'Whoa, whoa, whoa!', 'Is this how everyone drives in Germany?'],
 'brake': ['Whoa! Easy!', 'Oh dear!', 'Blimey!', 'My camera!', 'Gosh, that was sudden!', 'Oops!'],
 'crash': ['Bloody hell!', 'Was that our fault?', 'Oh no, oh no, oh no!', 'I hope my insurance covers this!',
           'That is going on the internet!', 'Is everyone alright?'],
 'drift': ['Is this normal in Germany?', 'Like in the movies!', 'Oh my, we are sideways!', 'Brilliant! Absolutely mental!', 'Please do not do that again!'],
 'like': ['Oh, I love this! Very German!', 'Lovely music!', 'This is brilliant, turn it up!', 'Ah, this reminds me of my holidays!',
          'What is this song? I must buy it!'],
 'hate': ['Hmm. Interesting music.', 'Could we have something else, perhaps?', 'This is a bit loud for me.',
          'Oh dear, is this popular here?', 'Not really my cup of tea.'],
 'happy': ['Lovely city, lovely driver!', 'This is the best taxi ride of my life!', 'You are a very good driver, thank you!',
           'Wonderful! I will tell all my friends!', 'Such a nice view from here!', 'Germany is fantastic!'],
 'slow': ['No hurry, I enjoy the view.', 'Are we there yet? Just asking.', 'Take your time, but my wife is waiting.',
          'Is this the scenic route?', 'Oh, look at that building! Very nice.', 'We are a bit slow, no?'],
 'bye': ['Thank you so much! Danke schön!', 'Here you go! Keep the change!', 'Wonderful ride! Auf Wiedersehen!',
         'Cheers, mate! Thank you!', 'Danke! Did I say that right?', 'Brilliant! Thank you very much!'],
 'bad': ['Hmm. I will write a review.', 'That was not very nice.', 'I think I will walk next time.', 'Not quite what I expected.',
         'Oh dear. One star, I am afraid.'],
 'muse': ['I am from Manchester! First time in Brückstadt.', 'Do you know a good place for sausages? Wurst?',
          'The buildings here are so colourful!', 'My wife wants to see the harbour. I want to see the beer.',
          'How do you say thank you again? Danke? Yes!', 'Is it always this busy here?'],
 'chat0': ['I am from Manchester! First time in Brückstadt. Very nice!', 'The weather is better than at home. That is not difficult.',
           'My wife and I are here for our anniversary. Thirty years!', 'Your English is much better than my German!'],
 'chat1': ['Do you have Schlager? I love Schlager!', 'I like everything. Except bagpipes.', 'Play something typically German, please!',
           'In England we have the Beatles. What do you have?'],
 'chat2': ['What should I see here? The Rathausplatz? Wonderful!', 'Is the fish market good? I love fish and chips.',
           'Where can I buy a souvenir? Something with the bridge on it?', 'Is the old theatre open tonight? We love theatre.'],
}

L['hip'] = {
 'hi': ['Hey. Da hin, bitte. Hätte auch Rad fahren können, aber egal.', 'Servus. Hier die Adresse, wenn das passt.',
        'Hi. Kurze Frage: Ist das ein Elektroauto? Nein? Okay, schade.', 'Hallo. Ich hab heute einen Pitch, also bitte entspannt fahren.',
        'Hey du. Fahr einfach, ich bin nicht im Stress.', 'Moin. Ich bin Jonas. Wir duzen uns, oder?',
        'Servus. Kann ich das Fenster ein bisschen aufmachen?', 'Hey! Ich hab dich in der App gar nicht gesehen. Egal, los.'],
 'fast': ['Bro, chill mal.', 'Ey, langsam, mein Hafer-Latte!', 'Puh, das ist mir zu viel Tempo gerade.', 'Wir müssen nicht rasen, ehrlich.',
          'Das ist nicht so achtsam, finde ich.', 'Krass schnell. Bisschen too much.'],
 'brake': ['Meine Hafermilch!', 'Oh, okay, wow.', 'Mein Laptop, Alter!', 'Uff. Das war ruckig.', 'Puh.', 'Hoppla.'],
 'crash': ['Okay, das war jetzt nicht so achtsam.', 'Alter! Alles okay bei dir?', 'Das war heftig. Ich brauch kurz einen Moment.',
           'Ich glaube, das Universum will mir was sagen.', 'Shit. Ist was kaputt?', 'Mega unentspannt gerade.'],
 'drift': ['Puh. Bisschen viel Energie gerade.', 'Was war das denn?', 'Ich bin eher so Team gerade aus.', 'Okay, Respekt. Aber bitte nicht noch mal.',
           'Das ist so gar nicht nachhaltig für die Reifen.'],
 'like': ['Oh, schöner Sender. Sehr entspannt.', 'Das ist genau mein Vibe.', 'Lass das laufen, das ist gut.', 'Sehr nice. Das hör ich beim Arbeiten.',
          'Ah, das kenn ich aus meiner Playlist.'],
 'hate': ['Kannst du das bitte wechseln? Schlager geht gar nicht.', 'Hm, nicht so meins.', 'Das ist mir ein bisschen zu aggressiv.',
          'Kannst du was Ruhigeres machen?', 'Ehrlich gesagt tut das ein bisschen weh.'],
 'happy': ['Gute Vibes hier drin.', 'Du fährst echt angenehm.', 'Ich fühl mich voll entspannt.', 'Das ist die beste Fahrt seit Wochen.',
           'Danke, dass du so ruhig fährst.', 'Ich geb dir fünf Sterne, versprochen.'],
 'slow': ['Passt schon. Entschleunigung.', 'Langsam ist auch ein Lifestyle.', 'Ich komm schon nicht zu spät. Oder?',
          'Mit dem Rad wär ich jetzt schon da, aber okay.', 'Alles gut, ich mach so lange Atemübungen.', 'Ist hier Stau oder fährst du einfach so?'],
 'bye': ['Danke dir, Rest ist für dich.', 'Mach es gut, Bro.', 'Merci! Schönen Tag dir noch.', 'Danke. War voll angenehm.',
         'Stimmt so. Bleib entspannt.', 'Ciao! Ich empfehl dich weiter.'],
 'bad': ['Hm. Kein gutes Karma.', 'Das war echt stressig.', 'Nächstes Mal nehm ich das Lastenrad.', 'Ich muss das erst mal verarbeiten.',
         'Sorry, aber das war nicht gut.'],
 'muse': ['Ich mach gerade was mit Medien. So Podcast.', 'Kennst du das Café am Hafen? Die haben Hafermilch in drei Sorten.',
          'Ich überleg, nach Lissabon zu ziehen. Alle ziehen nach Lissabon.', 'Mein Mitbewohner hat jetzt einen Sauerteig. Der heißt Kevin.',
          'Ich trink seit einem Monat keinen Kaffee mehr. Also fast keinen.', 'Taxifahren ist eigentlich voll analog. Mag ich.'],
 'chat0': ['Mir gehts gut. Bisschen müde vom Yoga.', 'Ich mach gerade was mit Medien. So Podcast. Über Podcasts.',
           'Ich hab heute ein Vorstellungsgespräch. Bei einem Start-up für Hafermilch.', 'Das Wetter ist perfekt für einen Spaziergang am Wasser.'],
 'chat1': ['Chill Wave ist der einzige Sender, den man hören kann.', 'Am liebsten Indie. Oder irgendwas mit Synthies.',
           'Rock geht auch, wenn er nicht zu laut ist.', 'Schlager nur ironisch. Und auch dann eher nicht.'],
 'chat2': ['Die alte Lagerhalle am Hafen wird bald Coworking. Wild, oder?', 'Im Kiez gibt es einen veganen Imbiss. Viel besser als er klingt.',
           'Geh mal abends an die Palmenpromenade. Sonnenuntergang dort ist magisch.', 'Der Flohmarkt am Sonntag beim Fischmarkt ist ein Geheimtipp.'],
}

L['oma'].update({
 'hitped': ['Um Gottes willen, da lag doch ein Mensch!', 'Sie haben jemanden angefahren! Halten Sie doch an!', 'Ich zittere am ganzen Körper.'],
 'cops': ['Die Polizei! Was haben Sie nur angestellt?', 'Ach du lieber Gott, Blaulicht! Ich war noch nie in so etwas verwickelt.', 'Ich will nicht ins Gefängnis, ich hab Rheuma!'],
 'nostop': ['Hier steige ich nicht aus, da ist ja die Polizei!', 'Fahren Sie weiter, mein Lieber, die stecken mich sonst gleich mit ein.', 'Nicht anhalten! Erst müssen die weg sein.'],
 'escaped': ['Puh, sind sie weg? Mein Herz rast.', 'Gott sei Dank, die sind weg.', 'Das erzähle ich keinem. Nicht mal meiner Schwester.'],
})
L['boss'].update({
 'hitped': ['Sind Sie wahnsinnig? Das war ein Mensch!', 'Ich war nie hier, verstanden?', 'Das gibt Ärger. Großen Ärger.'],
 'cops': ['Polizei? Ich habe keine Zeit für so etwas!', 'Wenn das in die Zeitung kommt, sind Sie erledigt.', 'Hängen Sie die ab. Sofort.'],
 'nostop': ['Ich steige doch nicht vor der Polizei aus! Weiterfahren!', 'Glauben Sie, ich will mit aufs Revier? Fahren Sie!', 'Erst die Polizei loswerden, dann zahle ich.'],
 'escaped': ['Gut. Das bleibt unter uns.', 'Effizient gelöst. Jetzt aber zum Ziel.', 'Endlich. Ich habe einen Ruf zu verlieren.'],
})
L['kev'].update({
 'hitped': ['Alter! Der ist geflogen! Ey, das war nicht cool.', 'Bruder, der hat sich gerade so gedreht!', 'Oh nein, oh nein, der steht doch wieder auf, oder?'],
 'cops': ['Bullen! Gib Gas, Bruder, gib Gas!', 'Ey, Verfolgungsjagd! Wie im Film!', 'Blaulicht, Alter! Jetzt wird es lustig!'],
 'nostop': ['Bist du verrückt? Doch nicht vor den Bullen!', 'Weiter, weiter! Ich steig erst aus, wenn die weg sind.', 'Bruder, die warten doch nur auf mich!'],
 'escaped': ['Abgehängt! Du bist eine Legende!', 'Ehrenmann! Die haben keine Chance!', 'Haha, ciao, Polizei!'],
})
L['tour'].update({
 'hitped': ['Oh my god, you hit someone!', 'Is he alright? Please tell me he is alright!', 'This is not what the travel guide said!'],
 'cops': ['The police? Oh no, oh no, oh no!', 'Is this a normal German taxi ride?', 'My wife is going to kill me!'],
 'nostop': ['I am not getting out with the police right there!', 'Please, keep driving! I have a flight on Tuesday!', 'Not here! Lose them first!'],
 'escaped': ['Brilliant! I think we lost them!', 'What a story for the pub at home!', 'Phew. Is it always like this here?'],
})
L['hip'].update({
 'hitped': ['Alter, das war ein Mensch! Halt an!', 'Okay, das ist richtig schlechtes Karma.', 'Ich glaub, mir wird schlecht.'],
 'cops': ['Polizei? Ich hab meinen Ausweis gar nicht dabei!', 'Bro, das ist gerade zu viel Energie.', 'Ich will das nicht auf meinem Instagram haben.'],
 'nostop': ['Hier aussteigen? Mit Blaulicht? Nein danke.', 'Lass mal weiterfahren, bis die weg sind.', 'Ich steig da jetzt nicht aus, sorry.'],
 'escaped': ['Okay. Atmen. Wir sind sicher.', 'Respekt. Das war wild.', 'Puh. Ich brauch einen Tee.'],
})

ZENTRALE = {
 'Altstadt': ['Zentrale an Taxi eins: Kundschaft in der Altstadt. Bitte abholen.', 'Taxi eins, bitte kommen. Fahrgast wartet in der Altstadt.',
              'Neuer Auftrag in der Altstadt. Der Kunde steht schon bereit.'],
 'Kiez': ['Zentrale an Taxi eins: Kundschaft im Kiez. Bitte abholen.', 'Taxi eins, Fahrgast im Kiez. Bitte zügig.',
          'Neuer Auftrag im Kiez. Augen offen halten.'],
 'Downtown': ['Zentrale an Taxi eins: Kundschaft in Downtown. Bitte abholen.', 'Taxi eins, Auftrag in Downtown. Der Kunde hat es eilig.',
              'Neuer Auftrag in Downtown, zwischen den Hochhäusern.'],
 'Hafen': ['Zentrale an Taxi eins: Kundschaft am Hafen. Bitte abholen.', 'Taxi eins, Fahrgast wartet am Hafen.',
           'Neuer Auftrag am Hafen. Achtung, viele Lastwagen unterwegs.'],
}

if __name__ == '__main__':
    import json, os
    here = os.path.dirname(os.path.abspath(__file__))
    out = []
    game = {}
    for t, kinds in L.items():
        game[t] = {}
        for k, arr in kinds.items():
            game[t][k] = []
            for i, txt in enumerate(arr):
                lid = f'{t}_{k}_{i+1:02d}'
                out.append({'id': lid, 'voice': t, 'text': txt, 'en': t == 'tour'})
                game[t][k].append([lid, txt])
    game['zen'] = {}
    for dname, arr in ZENTRALE.items():
        key = 'dispatch_' + dname
        game['zen'][key] = []
        for i, txt in enumerate(arr):
            lid = f'zen_{dname.lower()}_{i+1:02d}'
            out.append({'id': lid, 'voice': 'zen', 'text': txt, 'en': False})
            game['zen'][key].append([lid, txt])
    json.dump(out, open(os.path.join(here, 'lines.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(game, open(os.path.join(here, 'lines_game.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print(len(out), 'Zeilen,', sum(len(x['text']) for x in out), 'Zeichen')
