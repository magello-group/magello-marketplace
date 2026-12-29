# Magellos skills för Claude

En gemensam lista över Magellos skills. Du lägger till en adress en gång och väljer sedan vilka skills du vill ha.

| Skill | Vad den gör | Repo |
|---|---|---|
| Magello design (`magello-design`) | Lär Claude hur Magello ser ut och låter | [design-guidelines](https://github.com/magello-group/design-guidelines) |
| cv-compact | Kortar ner långa konsult-CV:n, både sidor och filstorlek | [cv-compact](https://github.com/magello-group/cv-compact) |

[![Spela instruktionsfilmen: Installera Magellos skills i Claude](film/stillbild.png)](https://magello-group.github.io/magello-marketplace/film/installera-magellos-skills.mp4)

**[Se instruktionsfilmen (58 sekunder, med musik)](https://magello-group.github.io/magello-marketplace/film/installera-magellos-skills.mp4)**

## Installera i Claude-appen

1. Öppna **Plugins** i sidomenyn. Välj **Add** och **Add marketplace**.
2. Klistra in adressen, slå på **Sync automatically** och klicka på **Sync**:

   ```text
   magello-group/magello-marketplace
   ```

3. Håll muspekaren över den skill du vill ha och klicka på **+**.
4. Starta en ny session.

## Installera med terminalen

```bash
claude plugin marketplace add magello-group/magello-marketplace
```

Installera sedan de skills du vill ha:

```bash
claude plugin install magello-design@magello
```

```bash
claude plugin install cv-compact@magello
```

## Uppdatera

Med **Sync automatically** uppdateras dina skills av sig själva. Det kräver att Claudes GitHub-app har åtkomst till repot. Annars väljer du **Check for updates** i marknadsplatsens meny under **Plugins**. Då syns även nya skills i listan.

## Lägg till en ny skill i listan

1. Skapa ett eget repo för skillen, med `.claude-plugin/plugin.json` och `skills/<namn>/SKILL.md`. Lägg ingen egen `marketplace.json` där.
2. Lägg till en post i [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) och en rad i tabellen ovan. Filmen görs i `film/kalla`, se `rendera.py`.
3. Kontrollera med `claude plugin validate .` och pusha.

Repot är publikt. Lägg aldrig in personuppgifter eller kunddata.
