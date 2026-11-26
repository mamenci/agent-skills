# Standardizzazione della validazione dei prezzi

## Controllo dei file

- `main.py` riceve il prezzo come stringa e lo passa a `ShoppingList.add_item`. Se il prezzo non è valido, mostra l'errore e lo richiede nuovamente.
- `service.py` valida il prezzo tramite `valida_importo`, seguendo la skill `euro-import-validator`, e salva il risultato come `Decimal`.
- `utils.py` contiene `format_currency`, usata per mostrare prezzi e totale.

## Modifiche effettuate

Da `utils.py` sono state rimosse due funzioni non più usate nel progetto:

- `parse_amount`: era una seconda validazione, incompatibile con la skill perché accettava il punto come separatore decimale e restituiva un `float`.
- `is_positive`: era usata soltanto dalla vecchia `parse_amount`.

Non sono state apportate modifiche a `main.py` o `service.py` durante questa standardizzazione. Eventuale codice esterno che importava le funzioni rimosse dovrà essere aggiornato.

## Verifiche

- `python3 -m unittest -v test_service`: tre test superati, comprendenti importi validi, errori, inserimento e totale.
- Menu interattivo con input simulati: verificati il rifiuto di `10,` e `0`, il successivo inserimento di `1.234,56` e la visualizzazione di lista e totale.
- Controllo dei file Python del progetto: nessun riferimento rimasto a `parse_amount` o `is_positive`.

Il confronto tra la versione generata dal prompt base e quella con la skill è documentato in `confronto-validazione.md`.

## Verifica della coerenza tra i file

Il percorso ordinario è coerente: `main.py` passa la stringa a `service.py`, il servizio valida e salva un `Decimal`, e `utils.py` formatta prezzi e totale. È stato verificato anche che un prezzo non valido non venga aggiunto e che il totale cambi dopo la rimozione di un prodotto.

È emerso un limite per importi molto grandi: `valida_importo` li accetta senza un massimo, mentre la somma in `ShoppingList.total()` usava la precisione corrente di `Decimal` e poteva arrotondare il totale. Nella prova, il prezzo `1234567890123456789012345678,99` era stato salvato esattamente, ma il totale risultava `1234567890123456789012345679`.

## Correzione del totale

`ShoppingList.total()` ora usa una precisione locale adeguata al numero e alla dimensione dei prezzi, senza cambiare la precisione globale di `Decimal`. La somma dei prezzi accettati rimane esatta. Come concordato, i prezzi inseriti con più di due decimali continuano a essere rifiutati: non vengono troncati.

Verifiche eseguite: quattro test superati con `python3 -m unittest -v test_service`, incluso il totale di importi grandi con riporto; nel menu, `1,239` è stato rifiutato e il prezzo `1234567890123456789012345678,99` è stato mostrato identico nel totale.
