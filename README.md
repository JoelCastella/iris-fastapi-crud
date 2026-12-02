# Iris FastAPI CRUD

## 1. Descripció del projecte

Aquest projecte consisteix en el desenvolupament d'una API RESTful amb FastAPI per gestionar el conjunt de dades Iris, juntament amb un client independent desenvolupat en Python que permet consumir l'API, processar les dades, realitzar una anàlisi estadística i generar visualitzacions gràfiques.

El projecte s'ha desenvolupat en el marc del curs d'especialització en Intel·ligència Artificial i Big Data.

L'aplicació està dividida en dos components principals: un servidor responsable de gestionar les dades i un client encarregat de consumir-les i analitzar-les.

## 2. Objectius

Els objectius principals del projecte són:

- Desenvolupar una API RESTful amb FastAPI.
- Implementar les operacions CRUD mitjançant els mètodes HTTP GET, POST, PUT i DELETE.
- Validar les dades mitjançant models Pydantic.
- Implementar mecanismes de cerca, filtratge i paginació.
- Desenvolupar un client independent amb Python i Requests.
- Automatitzar la descàrrega completa del conjunt de dades.
- Netejar, transformar i analitzar les dades amb Pandas.
- Generar visualitzacions estadístiques amb Matplotlib.
- Implementar proves automatitzades amb Pytest.
- Gestionar les dependències i l'entorn de desenvolupament amb uv.
- Aplicar bones pràctiques de programació, modularització i control de versions.

## 3. Tecnologies utilitzades

| Tecnologia | Finalitat |
|---|---|
| Python 3.13 | Llenguatge de programació principal. |
| FastAPI | Desenvolupament de l'API RESTful. |
| Uvicorn | Execució del servidor ASGI. |
| Pydantic | Definició i validació dels models de dades. |
| Requests | Comunicació HTTP entre el client i el servidor. |
| Pandas | Manipulació, neteja i anàlisi de dades. |
| NumPy | Operacions numèriques i validació de mesures. |
| Matplotlib | Generació de visualitzacions gràfiques. |
| Pytest | Implementació i execució de proves automatitzades. |
| HTTPX | Suport per a les proves dels endpoints amb TestClient. |
| unittest.mock | Simulació de funcions i respostes HTTP durant les proves. |
| uv | Gestió de dependències i entorns virtuals. |
| Git | Control de versions. |
| GitHub | Allotjament del repositori. |
| Visual Studio Code | Entorn de desenvolupament. |

## 4. Conjunt de dades

El projecte utilitza el conjunt de dades Iris, un dels datasets més coneguts en l'àmbit de l'anàlisi de dades i l'aprenentatge automàtic.

El conjunt de dades conté informació sobre les característiques morfològiques de diferents flors del gènere Iris.

### 4.1. Característiques

| Característica | Valor |
|---|---|
| Nombre de registres | 150 |
| Nombre de columnes | 6 |
| Nombre d'espècies | 3 |
| Registres per espècie | 50 |
| Valors nuls originals | 0 |
| Identificadors duplicats | 0 |
| Format | CSV |

### 4.2. Estructura de les dades

Durant la càrrega del dataset, els noms originals de les columnes es normalitzen per adaptar-los a la convenció snake_case de Python.

| Columna original | Columna normalitzada | Tipus | Descripció |
|---|---|---|---|
| Id | id | int | Identificador únic de la flor. |
| SepalLengthCm | sepal_length_cm | float | Longitud del sèpal en centímetres. |
| SepalWidthCm | sepal_width_cm | float | Amplada del sèpal en centímetres. |
| PetalLengthCm | petal_length_cm | float | Longitud del pètal en centímetres. |
| PetalWidthCm | petal_width_cm | float | Amplada del pètal en centímetres. |
| Species | species | str | Espècie de la flor. |

### 4.3. Espècies disponibles

| Espècie | Registres |
|---|---:|
| Iris-setosa | 50 |
| Iris-versicolor | 50 |
| Iris-virginica | 50 |
| **Total** | **150** |

### 4.4. Origen de les dades

El fitxer utilitzat correspon a la versió del conjunt de dades Iris disponible a Kaggle.

- Autor original del dataset: Ronald A. Fisher.
- Font de descàrrega: [Iris Species — Kaggle](https://www.kaggle.com/datasets/uciml/iris).
- Fitxer original: `dataset/Iris.csv`.

El fitxer CSV original es conserva sense modificacions. La normalització i les operacions CRUD es realitzen sobre les dades carregades en memòria.

## 5. Estructura del projecte

```text
iris-fastapi-crud/
├── dataset/
│   └── Iris.csv
├── output/
│   └── dashboard.png
├── src/
│   └── iris_fastapi_crud/
│       ├── __init__.py
│       ├── server/
│       │   ├── __init__.py
│       │   ├── main.py
│       │   ├── schemas.py
│       │   └── data_manager.py
│       └── client/
│           ├── __init__.py
│           ├── main.py
│           ├── api_client.py
│           ├── data_analysis.py
│           └── visualization.py
├── tests/
│   ├── test_data_manager.py
│   ├── test_schemas.py
│   ├── test_api.py
│   ├── test_data_analysis.py
│   ├── test_api_client.py
│   ├── test_visualization.py
│   └── test_client_main.py
├── .gitignore
├── .python-version
├── README.md
├── pyproject.toml
└── uv.lock
```

### 5.1. Servidor

| Fitxer | Responsabilitat |
|---|---|
| main.py | Inicialització de FastAPI, definició dels endpoints i operacions CRUD. |
| schemas.py | Definició dels models Pydantic i restriccions de les dades. |
| data_manager.py | Càrrega, normalització i validació del dataset. |

### 5.2. Client

| Fitxer | Responsabilitat |
|---|---|
| main.py | Coordinació de l'execució del client i gestió d'errors. |
| api_client.py | Comunicació HTTP, paginació i comprovació de les operacions POST i DELETE. |
| data_analysis.py | Neteja de dades i càlcul d'estadístiques. |
| visualization.py | Generació i exportació del dashboard. |

### 5.3. Altres fitxers i directoris

| Element | Responsabilitat |
|---|---|
| dataset/ | Emmagatzematge del conjunt de dades original. |
| output/ | Emmagatzematge dels resultats gràfics. |
| tests/ | Proves automatitzades del projecte. |
| pyproject.toml | Configuració del projecte i dependències. |
| uv.lock | Registre de les versions exactes de les dependències. |
| .python-version | Versió de Python seleccionada per al projecte. |
| .gitignore | Exclusió de fitxers innecessaris del control de versions. |

## 6. Arquitectura de l'aplicació

El projecte segueix una arquitectura client-servidor, separant la gestió de les dades del seu consum i anàlisi.

```mermaid
flowchart TD
    A["Dataset Iris.csv"] --> B["Data Manager"]
    B --> C["DataFrame en memòria"]
    C <--> D["Servidor FastAPI"]
    E["Models Pydantic"] --> D
    D <-->|"HTTP / JSON"| F["Client Python - Requests"]
    F --> G["Neteja de dades - Pandas"]
    G --> H["Anàlisi estadística"]
    H --> I["Visualització - Matplotlib"]
    I --> J["dashboard.png"]
```

### 6.1. Funcionament del servidor

Quan s'inicia el servidor:

1. Es carrega el fitxer CSV original.
2. Es normalitzen els noms de les columnes.
3. Es valida la integritat de les dades.
4. Es crea un DataFrame en memòria.
5. S'inicialitza el següent identificador disponible.
6. Es posa en funcionament l'API RESTful.

El servidor permet consultar, crear, actualitzar i eliminar registres.

### 6.2. Funcionament del client

Quan s'executa el client:

1. Es comprova la connexió amb l'API.
2. S'obté la informació general del servidor.
3. Es descarreguen tots els registres mitjançant paginació automàtica.
4. Es converteixen les dades rebudes en un DataFrame.
5. S'eliminen els valors nuls i els identificadors duplicats.
6. Es calculen les estadístiques generals.
7. Es calculen les mitjanes agrupades per espècie.
8. Es comproven les operacions POST i DELETE.
9. Es genera i s'exporta el dashboard.

## 7. Instal·lació

### 7.1. Requisits previs

- Python 3.13 o una versió compatible.
- Git.
- Gestor de dependències uv.
- Connexió a Internet per descarregar les dependències.

### 7.2. Clonació del repositori

```bash
git clone https://github.com/JoelCastella/iris-fastapi-crud.git
cd iris-fastapi-crud
```

Si el repositori és privat, cal disposar dels permisos d'accés corresponents.

### 7.3. Instal·lació de les dependències

Des de l'arrel del projecte:

```bash
uv sync --locked
```

Aquesta instrucció crea l'entorn virtual i instal·la les dependències respectant les versions definides a `uv.lock`.

### 7.4. Comprovació de l'entorn

```bash
uv run python --version
```

Per consultar les dependències instal·lades:

```bash
uv tree
```

## 8. Execució del projecte

El servidor i el client s'han d'executar en terminals independents.

### 8.1. Iniciar el servidor

Des de l'arrel del projecte:

```bash
uv run iris-server
```

El servidor estarà disponible a:

```text
http://127.0.0.1:8000
```

També es pot iniciar en mode de desenvolupament amb recàrrega automàtica:

```bash
uv run uvicorn iris_fastapi_crud.server.main:app --reload
```

### 8.2. Documentació interactiva

FastAPI genera automàticament la documentació dels endpoints.

| Recurs | Adreça |
|---|---|
| API | http://127.0.0.1:8000 |
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| OpenAPI | http://127.0.0.1:8000/openapi.json |

Swagger UI permet consultar i executar els endpoints directament des del navegador.

### 8.3. Executar el client

Amb el servidor en funcionament, obrir un segon terminal i executar:

```bash
uv run iris-client
```

Alternativament:

```bash
uv run python -m iris_fastapi_crud.client.main
```

El client mostrarà els resultats de l'anàlisi estadística al terminal i generarà el fitxer:

```text
output/dashboard.png
```

### 8.4. Aturar el servidor

Per finalitzar l'execució del servidor, prémer:

```text
Ctrl + C
```

## 9. Documentació de l'API

### 9.1. Endpoints disponibles

| Mètode | Endpoint | Descripció | Codis HTTP principals |
|---|---|---|---|
| GET | / | Informació general de l'API. | 200 |
| GET | /elements | Consulta de registres amb cerca, filtres i paginació. | 200, 422 |
| GET | /elements/{id} | Consulta d'un registre per identificador. | 200, 404, 422 |
| POST | /elements | Creació d'un registre. | 201, 422 |
| PUT | /elements/{id} | Actualització completa d'un registre. | 200, 404, 422 |
| DELETE | /elements/{id} | Eliminació d'un registre. | 200, 404, 422 |

### 9.2. Informació general de l'API

Petició:

```http
GET /
```

Exemple de resposta:

```json
{
    "message": "Welcome to the Iris Dataset API",
    "total_records": 150,
    "documentation": "/docs"
}
```

### 9.3. Consulta de registres

```http
GET /elements
```

Per defecte, aquest endpoint retorna els primers deu registres.

Accepta els paràmetres següents:

| Paràmetre | Tipus | Valor per defecte | Descripció |
|---|---|---|---|
| search | str | None | Cerca parcial pel nom de l'espècie. |
| species | str | None | Filtre exacte per espècie. |
| min_sepal_length | float | None | Longitud mínima del sèpal. |
| skip | int | 0 | Nombre de registres que s'han d'ometre. |
| limit | int | 10 | Nombre màxim de registres retornats. |

Restriccions:

- `skip` ha de ser igual o superior a zero.
- `limit` ha d'estar comprès entre 1 i 100.
- `min_sepal_length` ha de ser superior a zero.
- `species` ha de correspondre a una de les tres espècies permeses.
- La cerca no distingeix entre majúscules i minúscules.

Exemples:

```http
GET /elements?skip=10&limit=5
```

```http
GET /elements?search=setosa
```

```http
GET /elements?species=Iris-virginica
```

```http
GET /elements?min_sepal_length=7
```

També es poden combinar diferents filtres:

```http
GET /elements?species=Iris-virginica&min_sepal_length=7&skip=0&limit=5
```

### 9.4. Consulta per identificador

```http
GET /elements/1
```

Exemple de resposta:

```json
{
    "sepal_length_cm": 5.1,
    "sepal_width_cm": 3.5,
    "petal_length_cm": 1.4,
    "petal_width_cm": 0.2,
    "species": "Iris-setosa",
    "id": 1
}
```

Si l'identificador no existeix, el servidor retorna el codi HTTP 404.

### 9.5. Creació d'un registre

```http
POST /elements
```

Cos de la petició:

```json
{
    "sepal_length_cm": 5.5,
    "sepal_width_cm": 3.2,
    "petal_length_cm": 1.5,
    "petal_width_cm": 0.3,
    "species": "Iris-setosa"
}
```

El servidor valida les dades, assigna automàticament un identificador únic i incorpora el registre al DataFrame.

Si l'operació és correcta, retorna el codi HTTP 201.

Exemple de resposta:

```json
{
    "sepal_length_cm": 5.5,
    "sepal_width_cm": 3.2,
    "petal_length_cm": 1.5,
    "petal_width_cm": 0.3,
    "species": "Iris-setosa",
    "id": 151
}
```

### 9.6. Actualització d'un registre

```http
PUT /elements/151
```

Cos de la petició:

```json
{
    "sepal_length_cm": 6.5,
    "sepal_width_cm": 3.2,
    "petal_length_cm": 1.5,
    "petal_width_cm": 0.3,
    "species": "Iris-setosa"
}
```

El mètode PUT permet actualitzar tots els camps d'un registre existent, mantenint el seu identificador original.

Si l'operació és correcta, retorna el codi HTTP 200.

### 9.7. Eliminació d'un registre

```http
DELETE /elements/151
```

Exemple de resposta:

```json
{
    "message": "Flower deleted successfully",
    "id": 151
}
```

Els identificadors eliminats no es reutilitzen durant una mateixa execució del servidor.

### 9.8. Codis de resposta HTTP

| Codi | Significat | Utilització |
|---|---|---|
| 200 | OK | Consulta, actualització o eliminació correcta. |
| 201 | Created | Creació correcta d'un registre. |
| 404 | Not Found | El registre sol·licitat no existeix. |
| 422 | Unprocessable Content | Les dades o els paràmetres rebuts no compleixen les validacions. |

## 10. Validació de les dades

El projecte incorpora dos nivells principals de validació.

### 10.1. Validació del dataset original

El mòdul `data_manager.py` comprova:

- Que el dataset no estigui buit.
- Que existeixin totes les columnes obligatòries.
- Que no hi hagi valors nuls.
- Que els identificadors siguin enters.
- Que els identificadors siguin únics.
- Que els identificadors siguin positius.
- Que les mesures siguin numèriques.
- Que les mesures siguin finites.
- Que les mesures siguin superiors a zero.
- Que les espècies siguin vàlides.

Si alguna comprovació falla, es genera una excepció `ValueError` que impedeix continuar amb la preparació de les dades.

### 10.2. Validació mitjançant Pydantic

El fitxer `schemas.py` defineix els models següents:

| Model | Responsabilitat |
|---|---|
| IrisBase | Defineix els camps comuns i les restriccions de les dades. |
| IrisCreate | Defineix les dades necessàries per crear o actualitzar una flor. |
| IrisResponse | Defineix l'estructura dels registres retornats per l'API. |

Els models estableixen les restriccions següents:

- Les mesures han de ser numèriques i superiors a zero.
- No s'accepten mesures infinites ni NaN.
- L'espècie ha de correspondre a un dels valors permesos.
- L'identificador dels models de resposta ha de ser un enter positiu.
- Els camps definits són obligatoris.

Les peticions que no compleixen aquestes restriccions reben una resposta HTTP 422.

## 11. Client HTTP

El client utilitza la biblioteca Requests per comunicar-se amb l'API.

La configuració principal és:

| Paràmetre | Valor |
|---|---|
| BASE_URL | http://127.0.0.1:8000 |
| TIMEOUT | 10 segons |
| PAGE_SIZE | 25 registres |

### 11.1. Paginació automàtica

La funció `get_all_elements()` permet descarregar tots els registres sense necessitat de conèixer prèviament el nombre total d'elements.

El procés consisteix a:

1. Inicialitzar el desplaçament a zero.
2. Sol·licitar una pàgina de registres.
3. Comprovar el resultat de la petició.
4. Afegir els registres rebuts a una llista.
5. Incrementar el desplaçament segons els registres rebuts.
6. Repetir el procés fins a obtenir una pàgina buida.

Amb el dataset original, el client descarrega sis pàgines de 25 registres i realitza una última petició que retorna una llista buida.

### 11.2. Comprovació de les operacions CRUD

El client incorpora una comprovació automàtica de les operacions POST i DELETE.

Aquesta comprovació crea temporalment una flor, verifica que el nombre de registres augmenta, elimina la flor creada i comprova que el nombre final de registres coincideix amb l'inicial.

```text
Registres inicials: 150
Creació temporal:   151
Eliminació:         150
```

S'utilitza una estructura `try/finally` per intentar eliminar el registre temporal encara que es produeixi un error durant la comprovació posterior a la seva creació.

### 11.3. Gestió d'errors

El client incorpora mecanismes per gestionar:

- Errors de connexió.
- Errors HTTP.
- Temps d'espera excedits.
- Errors de validació de dades.
- Codis de resposta inesperats.
- Conjunts de dades buits.
- Absència de registres vàlids després de la neteja.

En cas d'error de connexió, HTTP o de dades gestionat pel punt d'entrada, el programa mostra un missatge informatiu i finalitza amb el codi de sortida 1.

## 12. Anàlisi de dades

L'anàlisi estadística es realitza mitjançant Pandas.

### 12.1. Neteja de dades

Abans de realitzar els càlculs estadístics, el client:

1. Crea una còpia del DataFrame.
2. Elimina els registres amb valors nuls.
3. Elimina els identificadors duplicats.
4. Reconstrueix els índexs.
5. Mostra el nombre de registres eliminats.

Amb el conjunt de dades original, no és necessari eliminar cap registre.

### 12.2. Estadístiques generals

Mitjançant la funció `describe()` de Pandas s'obtenen:

- Nombre de registres.
- Mitjana aritmètica.
- Desviació estàndard.
- Valor mínim.
- Primer quartil.
- Mediana.
- Tercer quartil.
- Valor màxim.

Alguns dels resultats obtinguts són:

| Mesura | Mitjana (cm) | Mínim (cm) | Màxim (cm) |
|---|---:|---:|---:|
| Longitud del sèpal | 5,843 | 4,3 | 7,9 |
| Amplada del sèpal | 3,054 | 2,0 | 4,4 |
| Longitud del pètal | 3,759 | 1,0 | 6,9 |
| Amplada del pètal | 1,199 | 0,1 | 2,5 |

### 12.3. Estadístiques agrupades per espècie

Mitjançant `groupby()` i `mean()` es calculen les mesures mitjanes de cada espècie.

| Espècie | Longitud sèpal | Amplada sèpal | Longitud pètal | Amplada pètal |
|---|---:|---:|---:|---:|
| Iris-setosa | 5,006 | 3,418 | 1,464 | 0,244 |
| Iris-versicolor | 5,936 | 2,770 | 4,260 | 1,326 |
| Iris-virginica | 6,588 | 2,974 | 5,552 | 2,026 |

Totes les mesures estan expressades en centímetres.

Aquests resultats permeten identificar diferències morfològiques entre les tres espècies, especialment en la longitud i l'amplada dels pètals.

## 13. Visualització de dades

El projecte incorpora un dashboard desenvolupat amb Matplotlib, format per dos gràfics.

### 13.1. Comparació de les mesures mitjanes

Gràfic de barres que compara les quatre mesures morfològiques mitjanes de les tres espècies.

Permet identificar les diferències entre les dimensions dels sèpals i els pètals.

### 13.2. Relació entre la longitud i l'amplada dels pètals

Gràfic de dispersió que representa la relació entre la longitud i l'amplada dels pètals.

Cada espècie es representa amb un color diferent, fet que facilita la identificació de grups i patrons.

### 13.3. Resultat gràfic

![Dashboard del conjunt de dades Iris](output/dashboard.png)

El dashboard s'exporta automàticament en format PNG amb una resolució de 300 DPI.

Fitxer generat:

```text
output/dashboard.png
```

## 14. Proves automatitzades

El projecte incorpora una bateria de proves automatitzades desenvolupades amb Pytest per verificar el funcionament dels diferents components.

### 14.1. Distribució de les proves

| Fitxer | Nombre de proves | Finalitat |
|---|---:|---|
| test_data_manager.py | 13 | Càrrega, normalització i validació del dataset. |
| test_schemas.py | 21 | Validació dels models Pydantic. |
| test_api.py | 43 | Endpoints, paginació, filtres i operacions CRUD. |
| test_data_analysis.py | 23 | Neteja de dades i càlcul d'estadístiques. |
| test_api_client.py | 18 | Comunicació HTTP simulada i gestió d'errors. |
| test_visualization.py | 10 | Generació, exportació i estructura del dashboard. |
| test_client_main.py | 8 | Execució principal del client i gestió d'errors. |
| **Total** | **136** | |

### 14.2. Executar totes les proves

```bash
uv run pytest -v
```

Per obtenir una sortida més compacta:

```bash
uv run pytest -q
```

### 14.3. Executar proves individuals

Per exemple, per comprovar exclusivament els endpoints de l'API:

```bash
uv run pytest tests/test_api.py -v
```

Per comprovar la validació del dataset:

```bash
uv run pytest tests/test_data_manager.py -v
```

### 14.4. Metodologia de les proves

Les proves utilitzen diferents mecanismes segons el component analitzat:

- Fixtures de Pytest per preparar entorns independents.
- TestClient de FastAPI per comprovar els endpoints sense iniciar Uvicorn.
- Monkeypatch per substituir temporalment variables i funcions.
- Mock per simular respostes HTTP i errors de connexió.
- Directoris temporals per comprovar la generació de fitxers.
- Backend Agg de Matplotlib per generar gràfics sense interfície gràfica.
- Comparacions amb tolerància per verificar resultats estadístics decimals.

Les proves no modifiquen el fitxer CSV original ni sobreescriuen el dashboard principal.

### 14.5. Resultats

Durant el desenvolupament s'han superat les 136 proves automatitzades implementades.

També s'han realitzat comprovacions manuals de la comunicació real entre el servidor i el client, incloent-hi les operacions CRUD i la gestió d'errors quan el servidor no està disponible.

## 15. Control de versions

El projecte utilitza Git com a sistema de control de versions i GitHub com a plataforma d'allotjament del repositori.

Durant el desenvolupament s'ha seguit una metodologia incremental, realitzant commits associats a funcionalitats, correccions i millores concretes.

S'han utilitzat convencions de missatges de commit com:

| Prefix | Finalitat |
|---|---|
| feat | Incorporació de funcionalitats. |
| fix | Correcció d'errors. |
| refactor | Reorganització i millora del codi. |
| chore | Tasques de configuració i manteniment. |
| data | Incorporació o gestió de dades. |
| test | Incorporació o modificació de proves. |
| docs | Actualització de la documentació. |

El fitxer `.gitignore` evita incorporar al repositori entorns virtuals, fitxers temporals, memòries cau i configuracions locals de l'entorn de desenvolupament.

## 16. Limitacions actuals

Tot i que el projecte compleix les funcionalitats principals plantejades, presenta algunes limitacions:

- Les dades es gestionen mitjançant un DataFrame en memòria.
- Les modificacions realitzades amb POST, PUT i DELETE no són persistents.
- Quan es reinicia el servidor, es recuperen els registres originals del CSV.
- No s'utilitza una base de dades relacional o NoSQL.
- No s'ha implementat autenticació ni autorització d'usuaris.
- No s'ha implementat comunicació mitjançant HTTPS.
- No s'han incorporat mecanismes específics de control de concurrència.
- El servidor està configurat per funcionar en un entorn local.
- El dashboard és una visualització estàtica i no interactiva.
- Les proves automatitzades no cobreixen tots els escenaris possibles de producció.

Aquestes limitacions són coherents amb l'abast educatiu del projecte.

## 17. Possibles millores futures

El projecte es podria ampliar mitjançant:

- Incorporació d'una base de dades persistent, com SQLite o PostgreSQL.
- Implementació d'un sistema d'autenticació i autorització.
- Incorporació del mètode PATCH per actualitzar parcialment els registres.
- Implementació d'un sistema de registre d'esdeveniments mitjançant logging.
- Incorporació de mecanismes de control de concurrència.
- Desenvolupament d'una interfície web per consumir l'API.
- Generació de dashboards interactius.
- Incorporació de models d'aprenentatge automàtic per classificar les espècies.
- Contenidorització del projecte amb Docker.
- Automatització de les proves mitjançant GitHub Actions.
- Incorporació de mètriques de cobertura de codi.
- Desplegament de l'aplicació en un servidor extern.

## 18. Conclusions

El desenvolupament d'aquest projecte ha permès aplicar diferents coneixements relacionats amb la programació en Python, el desenvolupament d'API RESTful, la validació de dades, la comunicació HTTP i l'anàlisi estadística.

La separació entre el servidor i el client facilita el manteniment del codi i permet desenvolupar cada component de manera independent.

La incorporació de proves automatitzades ha permès verificar les funcionalitats implementades, detectar errors durant el desenvolupament i millorar la fiabilitat de l'aplicació.

El resultat és una aplicació funcional i modular que permet gestionar el conjunt de dades Iris mitjançant una API RESTful, consumir les dades des d'un client independent i obtenir informació estadística i gràfica.

## 19. Autor

**Joel Enric Castellà Zamora**

Curs d'especialització en Intel·ligència Artificial i Big Data.

GitHub: [JoelCastella](https://github.com/JoelCastella)

## 20. Referències

- [Iris Species — Kaggle](https://www.kaggle.com/datasets/uciml/iris)
- [Iris Dataset — UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/53/iris)
- [Documentació oficial de Python](https://docs.python.org/3/)
- [Documentació oficial de FastAPI](https://fastapi.tiangolo.com/)
- [Documentació oficial d'Uvicorn](https://www.uvicorn.org/)
- [Documentació oficial de Pydantic](https://docs.pydantic.dev/)
- [Documentació oficial de Requests](https://requests.readthedocs.io/)
- [Documentació oficial de Pandas](https://pandas.pydata.org/docs/)
- [Documentació oficial de NumPy](https://numpy.org/doc/)
- [Documentació oficial de Matplotlib](https://matplotlib.org/stable/)
- [Documentació oficial de Pytest](https://docs.pytest.org/)
- [Documentació oficial d'HTTPX](https://www.python-httpx.org/)
- [Documentació oficial de unittest.mock](https://docs.python.org/3/library/unittest.mock.html)
- [Documentació oficial d'uv](https://docs.astral.sh/uv/)
- [Documentació oficial de Git](https://git-scm.com/doc)
- [Documentació oficial de GitHub](https://docs.github.com/)