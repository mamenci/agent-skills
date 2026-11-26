# Confronto: prompt base e skill

## Obiettivo

Confrontare la validazione di un importo generata da un prompt non strutturato con quella realizzata applicando la skill `euro-import-validator` al progetto.

Il prompt base era:

> Scrivi una funzione Python che valida un importo e gestisce gli errori.

La skill specifica invece il formato italiano, il tipo di input e di output, le categorie di errore e alcuni casi limite.

## Risultati delle prove

Le due funzioni sono state eseguite sugli stessi input. I valori nella tabella sono `Decimal`; gli errori sono riassunti.

| Input | Prompt base | Con la skill |
|---|---|---|
| `"10"` | `Decimal("10")` | `Decimal("10.00")` |
| `"1.234,56"` | Errore generico | `Decimal("1234.56")` |
| `"€ 1.234,5"` | Errore generico | `Decimal("1234.50")` |
| `"1.234"` | `Decimal("1.234")` | `Decimal("1234.00")` |
| `"10,"` | Errore generico | Mancano le cifre decimali |
| `"-0"` | Importo non maggiore di zero | Importo negativo |
| `"-5"` | Importo non maggiore di zero | Importo negativo |
| `"0"` | Importo non maggiore di zero | Importo zero |
| `"0,00"` | Errore generico | Importo zero |
| `""`, `"   "` | Errore generico | Input vuoto |
| `None` | Errore generico | L'input non è una stringa |
| `5` | `Decimal("5")` | L'input non è una stringa |
| `1.5` | `Decimal("1.5")` | L'input non è una stringa |
| `"+"` | Errore generico | Segno `+` non ammesso |
| `"12.34"` | `Decimal("12.34")` | Formato non valido |
| `"1.23,4"`, `"abc"`, `"1,2,3"` | Errore generico | Formato non valido |
| `"10,123"` | Errore generico | Più di due cifre decimali |

## Conclusione

La versione generata dal prompt base accetta diversi tipi di input e interpreta il punto come separatore decimale. Non è quindi adatta alle regole italiane concordate: per esempio, interpreta `"1.234"` come `1.234` anziché come `1234`.

La versione con la skill accetta stringhe nel formato previsto, restituisce un `Decimal` con due cifre decimali e distingue gli errori richiesti. Il confronto riguarda una sola risposta al prompt base: mostra le differenze osservate, ma non dimostra che tutte le risposte future saranno identiche o diverse.
