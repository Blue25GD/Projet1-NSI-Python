
const fs = require("fs");
const readline = require("readline");

const REGISTRY_FILE = "registry.txt";

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

const ask = (question) =>
    new Promise(resolve => rl.question(question, resolve));


function loadRegistry() {
    if (!fs.existsSync(REGISTRY_FILE)) {
        return {};
    }

    try {
        const data = JSON.parse(
            fs.readFileSync(REGISTRY_FILE, "utf-8")
        );

        return data && typeof data === "object" && !Array.isArray(data)
            ? data
            : {};
    } catch (error) {
        console.log("Erreur lors du chargement du répertoire.");
        return {};
    }
}


function saveRegistry(db) {
    try {
        fs.writeFileSync(
            REGISTRY_FILE,
            JSON.stringify(db, null, 4),
            "utf-8"
        );
    } catch (error) {
        console.log("Erreur lors de la sauvegarde.");
    }
}


async function addNumber(db) {
    while (true) {
        const name = (await ask("Nom (0 pour terminer) : ")).trim();

        if (name === "0") break;

        if (!name) {
            console.log("Le nom ne peut pas être vide.");
            continue;
        }

        const number = (await ask("Téléphone : ")).trim();

        if (!number) {
            console.log("Le numéro ne peut pas être vide.");
            continue;
        }

        db[name] = number;
        console.log(`Contact '${name}' enregistré.`);
    }
}


async function searchNumber(db) {
    const name = (await ask("Entrer un nom : ")).trim();

    if (Object.hasOwn(db, name)) {
        console.log("Le numéro recherché est :", db[name]);
    } else {
        console.log("Inconnu");
    }
}


async function displayMenu() {
    console.log(`
0 - Quitter
1 - Écrire dans le répertoire
2 - Rechercher dans le répertoire
`);

    return (await ask("Votre choix ? ")).trim();
}


async function main() {
    const db = loadRegistry();

    const actions = {
        "1": addNumber,
        "2": searchNumber
    };

    while (true) {
        const choice = await displayMenu();

        if (choice === "0") {
            saveRegistry(db);
            console.log("Répertoire sauvegardé. Au revoir !");
            break;
        }

        const action = actions[choice];

        if (action) {
            await action(db);
        } else {
            console.log("Commande inconnue.");
        }
    }

    rl.close();
}


main().catch(error => {
    console.error(error);
    rl.close();
});
