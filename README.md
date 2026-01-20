# FastAPI One-to-Many Példa

Ez a projekt bemutatja, hogyan lehet SQLAlchemy-vel egy egyszerű one-to-many kapcsolatot kezelni FastAPI környezetben.

## Fő funkciók
- Cikkek (Article) és hozzászólások (Comment) kezelése
- Adatbázis inicializálás és minta adatok feltöltése
- Kapcsolatok lekérdezése és kiírása

## Fájlok
- `main.py`: Fő futtatható script, amely inicializálja az adatbázist, feltölti minta adatokkal, és lekérdezi a kapcsolatokat.
- `models/article_comment_onetomany.py`: SQLAlchemy modellek (Article, Comment) és azok kapcsolata.
- `.env`: Adatbázis kapcsolati adatok (ne kerüljön verziókezelésbe!)
- `.env.example`: Példa környezeti változókhoz.

## Használat
1. Másold a `.env.example` fájlt `.env` néven, és töltsd ki a saját adatbázis adataiddal.
2. Telepítsd a szükséges csomagokat:
   ```bash
   pip install sqlalchemy python-dotenv psycopg2-binary
   ```
3. Indítsd el a programot:
   ```bash
   python main.py
   ```

## Példa kimenet
```
Article ID: 1
Number of comments: 2
Comment ID: 1
Comment ID: 2
```
