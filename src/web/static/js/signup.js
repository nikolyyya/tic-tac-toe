
const signupForm = document.getElementById('signupForm');
const message = document.getElementById('message');

signupForm.addEventListener('submit', async (event) => {
    event.preventDefault();

    const login = document.getElementById('login').value;
    const password = document.getElementById('password').value;

    try {
        const response = await apiFetch('/auth/signup', {
            method: 'POST',
            redirectOn401: false,
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                login: login,
                password: password
            })
        });

        const result = await response.json();

        if (response.status === 201) {
            message.textContent = 'Регистрация успешна! Теперь войдите.';
            signupForm.reset();
        } else {
            message.textContent = result.error || 'Ошибка регистрации';
        }

    } catch (error) {
        console.error(error);
        message.textContent = 'Ошибка соединения с сервером';
    }
});
