# French for the guide sections every business app shares (sign-in, staff, logo, texts, offline, plan, help).
import re
OS='{go:settings|Ouvrir les Réglages}'
def shared(sec, product):
    """Return the French body/title/jump for a shared section, or None if this section isn't shared."""
    i=sec['id']; txt=str(sec['body'])
    ex=re.findall(r'<b>([a-z]+\.[a-z]+)</b>',txt); ex=ex[0] if ex else 'ama.mensah'
    if i=='signin':
        return dict(t='Connexion et mot de passe', jump='Connexion', body=[["ol",[
         "Les <b>propriétaires</b> se connectent avec leur e-mail et le mot de passe envoyé par NYANSATEK. Le <b>personnel</b> se connecte avec le nom d’utilisateur donné par le propriétaire (par exemple <b>"+ex+"</b>).",
         "À la première connexion, vous devez choisir votre propre mot de passe. Utilisez au moins 8 caractères et ne le partagez pas : tout ce que vous faites est enregistré à votre nom.",
         "Oublié ? Les propriétaires touchent <b>Mot de passe oublié ?</b> sur la page de connexion et suivent l’e-mail. Le personnel demande au propriétaire, qui le réinitialise depuis Réglages → Utilisateurs.",
         "Pour changer de mot de passe à tout moment : Réglages → <b>Changer mon mot de passe</b>. "+OS,
         "Vous gérez plusieurs entreprises avec le même identifiant ? Réglages → <b>Changer d’entreprise</b>."]]])
    if i=='users':
        return dict(t='Identifiants et rôles du personnel', jump='Identifiants du personnel', body=[
         ["p","Donnez à chaque membre du personnel son propre identifiant. Chaque rôle ne voit que les écrans dont il a besoin : l’argent et les dossiers restent protégés."],
         ["ol",[
         "Allez dans Réglages → <b>Utilisateurs</b> → <b>Ajouter un utilisateur</b>. "+OS,
         "Saisissez son nom complet, un nom d’utilisateur (lettres et chiffres, ex. <b>"+ex+"</b>), son rôle et un mot de passe temporaire.",
         "Donnez-lui le nom d’utilisateur et le mot de passe temporaire. Il choisira son propre mot de passe à sa première connexion.",
         "Quelqu’un part ? Touchez <b>Modifier</b> à côté de son nom et mettez <b>Peut se connecter</b> sur <b>Non</b>. Son travail passé reste enregistré.",
         "Quelqu’un a oublié son mot de passe ? Touchez <b>Réinitialiser le mot de passe</b> et donnez-lui un nouveau mot de passe temporaire."]]])
    if i=='logo':
        return dict(t='Votre logo et les informations de l’entreprise', jump='Logo', body=[["ol",[
         "Allez dans Réglages. "+OS,
         "Dans <b>Informations sur l’entreprise</b>, vérifiez le nom, le téléphone et l’adresse. Ils s’impriment sur chaque reçu.",
         "Dans <b>Logo</b>, touchez <b>Ajouter un logo</b> et choisissez votre logo. Un logo carré sur fond blanc ou transparent rend le mieux (PNG ou JPG).",
         "Votre logo apparaît désormais sur les reçus, factures et impressions, et dans le menu à gauche.",
         "Dans <b>Pays et monnaie</b>, le propriétaire choisit le pays et la monnaie de l’entreprise : tous les montants de l’application s’affichent dans cette monnaie."]]])
    if i=='sms':
        return dict(t='SMS et votre nom d’expéditeur', jump='SMS et nom d’expéditeur', body=[
         ["tip","Les SMS aux clients ne sont disponibles que pour les entreprises au Ghana pour le moment. Ailleurs, l’application fonctionne normalement, sans SMS."],
         ["p","Au Ghana, l’application envoie automatiquement des SMS à vos clients aux bons moments, et le propriétaire peut envoyer un message à tout un groupe d’un coup."],
         ["ol",[
         "Les <b>SMS automatiques</b> partent tout seuls (voir la liste dans Réglages → SMS). Le propriétaire peut désactiver chacun d’eux. "+OS,
         "<b>Messages</b> envoie un SMS, ou le même SMS à tout un groupe. Tapez le message, ou touchez un message prêt à l’emploi : <b>{name}</b> est remplacé par le prénom de chaque personne. {go:sms|Ouvrir Messages}",
         "La boîte d’envoi montre chaque SMS : <b>Envoyé</b>, <b>En attente d’internet</b> (il part dès le retour de la connexion) ou <b>Échec</b> (pointez dessus pour voir pourquoi, ex. un mauvais numéro).",
         "Réglages → SMS indique combien de SMS vous avez utilisés ce mois-ci. Votre formule comprend 1 000 SMS par mois ; au-delà, chaque SMS est facturé 0,05 GH₵. Un long message compte pour 2 SMS ou plus."]],
         ["h","Envoyer sous votre propre nom"],
         ["p","Tant que votre nom d’expéditeur n’est pas approuvé, vos SMS viennent de <b>NYANSATEK</b>. Pour envoyer sous le nom de votre entreprise (propriétaires uniquement) :"],
         ["ol",[
         "Réglages → SMS → tapez le nom souhaité dans <b>Nom d’expéditeur demandé</b> : 3 à 11 lettres ou chiffres, ex. le nom de votre entreprise ou ses initiales. "+OS,
         "Touchez <b>Demander ce nom d’expéditeur</b>. NYANSATEK est prévenu immédiatement.",
         "Touchez <b>Imprimer la lettre d’autorisation</b>. Elle est pré-remplie : imprimez-la sur votre papier à en-tête, signez-la et apposez votre cachet.",
         "Envoyez à NYANSATEK, sur WhatsApp au +233 536 340 578 : la lettre signée, la preuve d’immatriculation de votre entreprise et la pièce d’identité du signataire.",
         "Les opérateurs mobiles l’approuvent, généralement en quelques jours ouvrés. Réglages affiche alors <b>approuvé et utilisé</b>, et vos SMS portent votre nom."]],
         ["tip","Choisissez un nom qui vous désigne clairement. Un simple mot courant (comme PHARMACIE ou ÉGLISE) est généralement refusé."]])
    if i=='offline':
        return dict(t='Pas d’internet ? Continuez à travailler', jump='Pas d’internet', body=[
         ["p","Tout est enregistré sur cet appareil comme en ligne : le travail ne s’arrête jamais quand le réseau coupe."],
         ["ol",[
         "Regardez le voyant en haut à droite : <b>Enregistré en ligne</b> signifie que tout est en sécurité en ligne.",
         "<b>Hors ligne</b> signifie que vous pouvez continuer : vos modifications attendent sur cet appareil et partent toutes seules au retour d’internet. Les SMS attendent aussi.",
         "Ne videz pas le navigateur et ne vous déconnectez pas tant que des modifications attendent, sinon elles seront perdues.",
         "Travaillez sur plusieurs appareils à la fois (un téléphone et l’ordinateur du bureau, par exemple) : chacun se met à jour en quelques secondes.",
         "Réglages → <b>Télécharger une copie</b> enregistre une sauvegarde de toutes vos données quand vous le souhaitez. "+OS,
         "Installez-la comme une application : Réglages → <b>Ajouter au bureau</b> (ou « Installer / Ajouter à l’écran d’accueil » de votre navigateur)."]]])
    if i=='plan':
        return dict(t='Votre formule et son renouvellement', jump='Votre formule', body=[["ol",[
         "Réglages → <b>Votre formule</b> affiche votre formule et la date jusqu’à laquelle elle est payée. "+OS,
         "Touchez <b>Renouveler</b> et payez par Mobile Money ou carte. Payer en avance ajoute un mois (ou une année) complet à votre date actuelle : aucun jour n’est perdu.",
         "Vous recevez des rappels à l’approche de la date. Si elle est dépassée, la connexion s’arrête jusqu’au renouvellement, mais vos données restent en sécurité."]]])
    if i=='help':
        return dict(t='Obtenir de l’aide', jump='Aide', body=[["p","Appelez NYANSATEK ou écrivez-nous sur WhatsApp au <b>+233 536 340 578</b>. La personne qui vous a vendu l’application est aussi là pour vous aider à démarrer et à former votre personnel."]])
    return None
