# APITRA – Lettore Totali Mensili Cartellino

Tool Python che interroga le API REST del gestionale **ND24** per recuperare i totali mensili del cartellino presenze aziendale.

## 🛠️ Tecnologie
- Python 3
- Libreria `requests`
- PyInstaller (compilazione `.exe`)

## 📋 Descrizione
Accetta la data come parametro da riga di comando o tramite input interattivo, effettua la chiamata autenticata all'endpoint e restituisce i dati in console. Distribuito anche come eseguibile Windows `.exe` per l'utilizzo su macchine senza Python installato.

## ✅ Funzionalità principali
- Chiamata API REST con autenticazione tramite token header
- Parametro data passabile da riga di comando o input manuale
- Avvio semplificato tramite file `.bat`
- Distribuzione come eseguibile autonomo Windows

## 💡 Punti di forza
- Integrazione con sistemi gestionali esterni tramite API
- Pensato per utenti non tecnici (avvio con doppio click)
- Facilmente adattabile ad altri endpoint della stessa API

## 🏢 Contesto d'uso
Ambito HR / gestione presenze — integrazione con il gestionale ND24.
