const guest = document.getElementById('guest');
const authorized = document.getElementById('authorized');
const createGameForm = document.getElementById('createGameForm');
const gameMode = document.getElementById('gameMode');
const createGameButton = document.getElementById('createGameButton');
const logoutButton = document.getElementById('logoutButton');
const message = document.getElementById('message');
const availableGames = document.getElementById('availableGames');
const availableGamesMessage = document.getElementById('availableGamesMessage');
const refreshGamesButton = document.getElementById('refreshGamesButton');

function updatePage() {
    const signedIn = Boolean(getAuth());
    guest.hidden = signedIn;
    authorized.hidden = !signedIn;
    logoutButton.hidden = !signedIn;
    if (signedIn) void loadAvailableGames();
}

async function loadAvailableGames() {
    if (refreshGamesButton.disabled || !getAuth()) return;

    refreshGamesButton.disabled = true;
    availableGamesMessage.textContent = 'Загружаем список…';

    try {
        const response = await apiFetch('/games/available');
        if (response.status === 401 || !getAuth()) return;
        if (!response.ok) throw new Error('Не удалось получить список игр');

        const games = await response.json();
        if (!getAuth()) return;
        availableGames.replaceChildren();

        for (const game of games) {
            const item = document.createElement('li');
            const name = document.createElement('span');
            name.textContent = `Партия ${game.id.slice(0, 8)}`;

            const link = document.createElement('a');
            link.className = 'button button-secondary';
            link.href = `/game/${encodeURIComponent(game.id)}`;
            link.textContent = 'Открыть';
            link.setAttribute('aria-label', `Открыть партию ${game.id.slice(0, 8)}`);

            item.append(name, link);
            availableGames.append(item);
        }
        availableGamesMessage.textContent = games.length ? '' : 'Пока нет партий со свободным местом.';
    } catch (error) {
        console.error(error);
        availableGamesMessage.textContent = 'Не удалось загрузить партии. Попробуй обновить список.';
    } finally {
        refreshGamesButton.disabled = false;
    }
}

createGameForm.addEventListener('submit', async (event) => {
    event.preventDefault();
    if (createGameButton.disabled) return;

    createGameButton.disabled = true;
    message.textContent = '';
    try {
        const response = await apiFetch('/game', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ mode: gameMode.value })
        });

        if (response.status === 401) return;
        if (!response.ok) {
            message.textContent = 'Не удалось создать игру';
            return;
        }

        const game = await response.json();
        window.location.href = `/game/${game.id}`;
    } catch (error) {
        console.error(error);
        message.textContent = 'Ошибка соединения с сервером';
    } finally {
        createGameButton.disabled = false;
    }
});

refreshGamesButton.addEventListener('click', loadAvailableGames);
logoutButton.addEventListener('click', async () => {
    try {
        await signOut();
    } catch (error) {
        console.error(error);
        message.textContent = 'Не удалось выйти из аккаунта. Попробуй ещё раз.';
    }
});
window.addEventListener('pageshow', updatePage);
