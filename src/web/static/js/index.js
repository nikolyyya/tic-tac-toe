
const guest = document.getElementById('guest');
const authorized = document.getElementById('authorized');
const createGameForm = document.getElementById('createGameForm');
const gameMode = document.getElementById('gameMode');
const createGameButton = document.getElementById('createGameButton');
const logoutButton = document.getElementById('logoutButton');
const message = document.getElementById('message');

function updatePage() {
    if (getAuth()) {
        guest.hidden = true;
        authorized.hidden = false;
    } else {
        guest.hidden = false;
        authorized.hidden = true;
    }
}

updatePage();

createGameForm.addEventListener('submit', async (event) => {
    event.preventDefault();
    if (createGameButton.disabled) return;

    createGameButton.disabled = true;
    message.textContent = '';
    try {
        const response = await apiFetch('/game', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ mode: gameMode.value })
        });

        if (!response || response.status === 401) return;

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

logoutButton.addEventListener('click', () => {
    clearAuth();
    updatePage();
});
