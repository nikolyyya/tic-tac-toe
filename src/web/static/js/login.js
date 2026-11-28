const loginForm = document.getElementById('loginForm');
const message = document.getElementById('message');

loginForm.addEventListener('submit', async (event) => {
    event.preventDefault();

    const login = document.getElementById('login').value;
    const password = document.getElementById('password').value;

    try {
        const credentials = `${login}:${password}`;

        const encodedCredentials = btoa(
            new TextEncoder()
                .encode(credentials)
                .reduce((data, byte) => data + String.fromCharCode(byte), '')
        );

        const authorization = `Basic ${encodedCredentials}`;

        const response = await apiFetch('/auth/login', {
            method: 'POST',
            redirectOn401: false,
            headers: {
                'Authorization': authorization
            }
        });

        if (response.ok) {
            const user = await response.json();
            saveAuth(login, password, user.id);
            window.location.replace(document.body.dataset.returnTo || '/');
        } else {
            message.textContent = 'Неверный логин или пароль';
        }

    } catch (error) {
        console.error(error);
        message.textContent = 'Ошибка соединения с сервером';
    }
});
