const gameUrl = `/game/${document.body.dataset.gameId}`;
const boardButtons = document.querySelectorAll('.cell');
const modeLabel = document.getElementById('gameMode');
const statusLabel = document.getElementById('status');
const roleLabel = document.getElementById('gameRole');
const errorLabel = document.getElementById('gameError');
const joinGameButton = document.getElementById('joinGameButton');
const mainMenuButton = document.getElementById('mainMenuButton');

const SYMBOLS = { 0: '', 1: 'X', 2: 'O' };
const REFRESH_DELAY = 1500;

let game = null;
let userId = null;
let isSubmitting = false;
let gameMissing = false;
let refreshFailed = false;
let actionError = '';
let refreshTimer;
let stateRequest;

document.getElementById('logoutButton').addEventListener('click', async () => {
    try {
        await signOut();
    } catch (error) {
        console.error(error);
        actionError = 'Не удалось выйти из аккаунта. Попробуй ещё раз.';
        render();
    }
});

function playerSymbol() {
    if (!game || !userId) return 0;
    if (game.player_x_id === userId) return 1;
    if (game.player_o_id === userId) return 2;
    return 0;
}

function isMyTurn() {
    return game && !game.game_over && playerSymbol() > 0 && game.current_player_id === userId;
}

function canJoin() {
    return game && userId && game.mode === 'player' && game.status === 'wait 2 player'
        && !game.player_o_id && userId !== game.player_x_id;
}

function gameStatus(symbol) {
    if (!game) return gameMissing ? 'Игра не найдена' : 'Загружаем игру…';
    if (game.game_over) {
        if (game.winner === 0) return 'Ничья';
        if (symbol) return game.winner === symbol ? 'Вы победили' : 'Вы проиграли';
        return `Победил игрок за ${SYMBOLS[game.winner]}`;
    }
    if (game.status === 'wait 2 player') {
        return canJoin() ? 'Свободно место за O' : 'Ждём второго игрока';
    }
    if (symbol) return isMyTurn() ? 'Ваш ход' : 'Ход соперника';
    return game.status === 'move o' ? 'Ход ноликов' : 'Ход крестиков';
}

function render() {
    const symbol = playerSymbol();
    const canMove = isMyTurn() && !isSubmitting && !refreshFailed;

    const status = gameStatus(symbol);
    if (statusLabel.textContent !== status) statusLabel.textContent = status;
    modeLabel.textContent = game ? (game.mode === 'computer' ? 'Игра с компьютером' : 'Игра вдвоём') : '';
    roleLabel.textContent = symbol ? `Вы играете за ${SYMBOLS[symbol]}` : '';
    errorLabel.textContent = actionError || (refreshFailed ? 'Не удалось обновить игру. Пробуем снова…' : '');
    joinGameButton.hidden = !canJoin();
    joinGameButton.disabled = isSubmitting || refreshFailed;
    mainMenuButton.hidden = !gameMissing && !game?.game_over;

    for (const button of boardButtons) {
        const row = Number(button.dataset.row);
        const col = Number(button.dataset.col);
        const cell = game?.cells[row][col] ?? 0;
        const mark = SYMBOLS[cell];
        button.textContent = mark;
        button.dataset.symbol = mark;
        button.disabled = !canMove || cell !== 0;
        button.setAttribute('aria-label', `Строка ${row + 1}, столбец ${col + 1}, ${mark || 'пусто'}`);
    }
}

function scheduleRefresh() {
    clearTimeout(refreshTimer);
    if (!isSubmitting && getAuth() && !gameMissing && !game?.game_over
        && (refreshFailed || game?.mode === 'player')) {
        refreshTimer = setTimeout(refreshGame, REFRESH_DELAY);
    }
}

async function refreshGame() {
    const controller = new AbortController();
    stateRequest = controller;

    try {
        const response = await apiFetch(`${gameUrl}/state`, { signal: controller.signal });
        if (response.status === 401 || controller.signal.aborted) return;
        if (response.status === 404) {
            game = null;
            gameMissing = true;
            refreshFailed = false;
            actionError = '';
            render();
            return;
        }
        if (!response.ok) throw new Error('Не удалось получить состояние игры');

        const nextGame = await response.json();
        if (controller.signal.aborted) return;
        game = nextGame;
        refreshFailed = false;
        render();
    } catch (error) {
        if (controller.signal.aborted) return;
        console.error(error);
        refreshFailed = true;
        render();
    } finally {
        if (stateRequest === controller) stateRequest = null;
        if (!controller.signal.aborted) scheduleRefresh();
    }
}

async function submitAction(url, options, failureMessage) {
    clearTimeout(refreshTimer);
    stateRequest?.abort();
    isSubmitting = true;
    actionError = '';
    render();

    let succeeded = false;
    try {
        const response = await apiFetch(url, { ...options, method: 'POST' });
        if (response.status === 401) return;
        if (!response.ok) {
            actionError = failureMessage;
            return;
        }

        game = await response.json();
        refreshFailed = false;
        succeeded = true;
    } catch (error) {
        console.error(error);
        actionError = 'Ошибка соединения с сервером';
    } finally {
        isSubmitting = false;
        render();
        if (succeeded) {
            scheduleRefresh();
        } else if (getAuth()) {
            void refreshGame();
        }
    }
}

function makeMove(row, col) {
    if (!isMyTurn() || isSubmitting || refreshFailed || game.cells[row][col] !== 0) return;

    const cells = game.cells.map(line => [...line]);
    cells[row][col] = playerSymbol();
    void submitAction(gameUrl, {
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ cells })
    }, 'Ход не принят. Поле будет обновлено.');
}

for (const button of boardButtons) {
    button.addEventListener('click', () => makeMove(Number(button.dataset.row), Number(button.dataset.col)));
}

joinGameButton.addEventListener('click', () => {
    if (canJoin() && !isSubmitting && !refreshFailed) {
        void submitAction(`${gameUrl}/join`, {}, 'Присоединиться не удалось. Возможно, место уже занято.');
    }
});

async function startGame() {
    if (!getAuth()) {
        window.location.replace('/login');
        return;
    }

    try {
        userId = await getUserId();
        if (userId) {
            await refreshGame();
        } else {
            statusLabel.textContent = 'Не удалось определить игрока';
            mainMenuButton.hidden = false;
        }
    } catch (error) {
        console.error(error);
        statusLabel.textContent = 'Не удалось загрузить игру';
        mainMenuButton.hidden = false;
    }
}

void startGame();
