
const guest = document.getElementById('guest');
const authorized = document.getElementById('authorized');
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

createGameButton.addEventListener('click', async () => {
    try {
        const response = await apiFetch('/game', {
            method: 'POST'
        });

        if (!response) return;

        if (!response.ok) {
            message.textContent = 'Не удалось создать игру';
            return;
        }

        const game = await response.json();

        window.location.href = `/game/${game.id}`;

    } catch (error) {
        console.error(error);
        message.textContent = 'Ошибка соединения с сервером';
    }
});

logoutButton.addEventListener('click', () => {
    clearAuth();
    updatePage();
});
