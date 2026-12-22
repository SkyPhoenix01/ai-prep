# S2G5 — Autenticazione a due fattori e chiavi fisiche in .NET, con Claude Code

**Stato:** DA_FARE = True  ← cancella questa riga quando hai finito

## Obiettivo
Aggiungere a un'app ASP.NET Core il **secondo fattore** (codice TOTP da un'app di autenticazione) e il login con **chiavi esterne**: passkey su una chiave hardware FIDO2 (es. YubiKey) o sul telefono. Lo fai con Claude Code, rivedendo ogni diff: è il caso perfetto per vedere la differenza tra vibe coding e uso professionale, perché in sicurezza un errore non si vede finché qualcuno non lo sfrutta.

## Cosa studiare (circa 45 minuti)
- **I fattori:** qualcosa che sai (password), che hai (telefono, chiave), che sei (biometria). 2FA = due fattori di tipo diverso.
- **TOTP** (RFC 6238): server e app condividono un segreto; il codice a 6 cifre deriva da segreto + ora corrente e cambia ogni 30 secondi. Servono i **codici di recupero** per quando perdi il telefono.
- **WebAuthn / FIDO2 / passkey:** al posto di un segreto condiviso c'è una **coppia di chiavi**. La chiave privata non lascia mai il dispositivo (chiave USB/NFC o telefono); il server conserva solo la chiave pubblica e verifica una firma. Resiste al phishing perché la firma è legata al dominio del sito.
- **Differenza pratica:** un codice TOTP si può farsi rubare da un sito finto; una passkey no.
- Da .NET 10, **ASP.NET Core Identity ha il supporto nativo alle passkey**; il 2FA con app di autenticazione c'era già.

## Cosa fare
1. In `set2_typescript/G5/dotnet` crea un'app con Identity:
   ```bash
   dotnet new webapp --auth Individual -f net10.0 -o AppSicura
   ```
2. Con Claude Code, in **plan mode**, fatti proporre un piano per:
   - attivare il 2FA con app di autenticazione (QR code + codici di recupero) e renderlo **obbligatorio** per una pagina `/Admin`;
   - aggiungere le **passkey** come metodo di accesso aggiuntivo (registrazione e login).
   Correggi il piano prima di fargli scrivere codice.
3. Prova tutto davvero: Microsoft Authenticator o Google Authenticator per il TOTP; per la passkey una chiave USB se ce l'hai, altrimenti Windows Hello o il telefono.
4. Fagli scrivere test (xUnit) almeno per: accesso a `/Admin` negato senza 2FA, consentito con 2FA.
5. **Revisione di sicurezza** (scrivila in `SICUREZZA.md`, 5–10 righe): dove viene salvato il segreto TOTP? I codici di recupero sono salvati in chiaro? Cosa succede se perdi la chiave? C'è un limite ai tentativi sbagliati?

## Attenzione
- Il segreto TOTP e i codici di recupero sono dati sensibili: niente screenshot del QR code nella repo (è pubblica!), niente database `app.db` committato (è già escluso da `.gitignore` come `*.db`).
- Usa un progetto tuo, non codice aziendale.

## Controllo serale
`dotnet build` e `dotnet test` verdi in `dotnet/`; `SICUREZZA.md` presente; nessun segreto o database nella repo.
