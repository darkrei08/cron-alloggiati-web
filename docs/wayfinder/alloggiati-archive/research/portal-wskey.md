# Research: portal-wskey

Per **scaricare l’ultima ricevuta o lo storico degli ultimi 30 giorni tramite WSKEY**:

1. Chiama `GenerateToken` con:
   - `Utente`
   - `Password`
   - `WsKey`
   La WSKEY viene generata dall’interfaccia grafica e il token restituito è temporaneo. ([alloggiatiweb.poliziadistato.it](https://alloggiatiweb.poliziadistato.it/PortaleAlloggiati//Download/Manuali/MANUALEWS.pdf?utm_source=openai#page=7))

2. Chiama il metodo SOAP `Ricevuta` passando:
   - `Utente`
   - `token`
   - `Data` nel formato `YYYY-MM-DDT00:00:00`

   Il metodo restituisce il PDF come `base64Binary`; sono accettate date degli **ultimi 30 giorni, escluso il giorno corrente**. ([alloggiatiweb.poliziadistato.it](https://alloggiatiweb.poliziadistato.it/PortaleAlloggiati//Download/Manuali/MANUALEWS.pdf?utm_source=openai#page=17))

```xml
<Ricevuta xmlns="AlloggiatiService">
  <Utente>UTENTE</Utente>
  <token>TOKEN_VALIDO</token>
  <Data>2026-12-01T00:00:00</Data>
  <PDF></PDF>
</Ricevuta>
```

Per ottenere **l’ultima ricevuta disponibile**, non esiste un metodo WS “ultima ricevuta”: prova le date a ritroso, iniziando da ieri, finché la risposta contiene un PDF. Per lo **storico**, ripeti la chiamata per ciascuna data degli ultimi 30 giorni; esistono ricevute solo nei giorni in cui sono state effettuate trasmissioni. ([alloggiatiweb.poliziadistato.it](https://alloggiatiweb.poliziadistato.it/PortaleAlloggiati/Download/Info/RICDIGALLO.pdf?utm_source=openai#page=1))

Le ricevute online non sono recuperabili oltre i 30 giorni; dopo il download devono essere conservate digitalmente per cinque anni. ([alloggiatiweb.poliziadistato.it](https://alloggiatiweb.poliziadistato.it/PortaleAlloggiati/FAQ.aspx?utm_source=openai))

### Sources:
- [Manuale Web Services – Polizia di Stato](https://alloggiatiweb.poliziadistato.it/PortaleAlloggiati/Download/Manuali/MANUALEWS.pdf)
- [Operazione SOAP `GenerateToken`](https://alloggiatiweb.poliziadistato.it/service/Service.asmx?op=GenerateToken)
- [Operazione SOAP `Ricevuta`](https://alloggiatiweb.poliziadistato.it/service/Service.asmx?op=Ricevuta)
- [FAQ Alloggiati Web](https://alloggiatiweb.poliziadistato.it/PortaleAlloggiati/FAQ.aspx)
