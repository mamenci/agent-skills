---
name: euro-import-validator
description: Genera o perfeziona la validazione Python di importi in euro scritti con i separatori italiani. Usala per implementare o rivedere la validazione di importi inseriti dall'utente, soprattutto quando è importante gestire formati e casi limite in modo coerente.
---

# Validazione degli importi in euro

Quando ti viene chiesto di implementare la validazione di importi in euro, segui questo contratto. Non integrarla in file non pertinenti né modificare altri comportamenti del progetto, a meno che non venga richiesto.

## Interfaccia

- Implementa `valida_importo(valore)`.
- Per gli input non validi, solleva `ImportoNonValidoError`, sottoclasse di `ValueError`.
- Per gli input validi, restituisci un `Decimal` con esattamente due cifre decimali.
- Usa messaggi d'errore chiari in italiano, distinguendo le categorie elencate sotto.

## Formato accettato e regole

- L'importo è espresso in euro.
- Usa la virgola come separatore decimale e, facoltativamente, il punto come separatore delle migliaia, per esempio `1.234,56`.
- Ammetti al massimo due cifre decimali. Se è presente la virgola, richiedi almeno una cifra dopo di essa.
- Ignora gli spazi e il simbolo `€`.
- Rifiuta il segno `+`.
- Rifiuta gli input vuoti o composti solo da spazi.
- Rifiuta tutti gli importi che iniziano con `-`, compreso `-0`.
- Rifiuta lo zero, compresi `0` e `0,00`.
- L'input deve essere una stringa; distingui questo errore da quello di input vuoto.

## Categorie di errore

Per ogni caso applicabile, segnala un errore chiaro e distinto in italiano:

- L'input non è una stringa.
- L'input è vuoto.
- L'importo è negativo.
- È presente il segno `+`.
- Mancano le cifre decimali dopo la virgola.
- L'importo ha più di due cifre decimali.
- Il formato non è valido.
- L'importo è zero.

Controlla se l'input è negativo prima di interpretarne il valore numerico, così `-0` viene segnalato come negativo. Rileva esplicitamente la virgola finale, in modo che `10,` venga segnalato come privo di cifre decimali e non come errore generico di formato. Gestisci gli errori in modo esplicito; non convertire silenziosamente valori non stringa.

## Esempi di accettazione

Validi:

- `"10"` → `Decimal("10.00")`
- `"1.234,56"` → `Decimal("1234.56")`
- `"€ 1.234,5"` → `Decimal("1234.50")`
- `"1.234"` → `Decimal("1234.00")`

Non validi:

- `"10,"` → mancano le cifre decimali
- `"-0"` e `"-5"` → importo negativo
- `"0"` e `"0,00"` → importo zero
- `""` e `"   "` → input vuoto
- `None`, `5` e `1.5` → l'input non è una stringa
- `"+"`, `"12.34"`, `"1.23,4"`, `"abc"` e `"1,2,3"` → errore di segno o di formato, a seconda del caso

Quando modifichi un'implementazione, prova gli esempi di accettazione e mantieni le categorie di errore specificate. Se un caso limite richiesto non è definito qui, chiedi chiarimenti prima di scegliere un comportamento che modifichi questo contratto.
