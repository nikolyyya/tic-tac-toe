const AUTH_KEY = 'auth';
const USER_ID_KEY = 'userId';

function saveAuth(login, password, userId) {
    const credentials = `${login}:${password}`;

    const encodedCredentials = btoa(
        new TextEncoder()
            .encode(credentials)
            .reduce((data, byte) => data + String.fromCharCode(byte), '')
    );

    sessionStorage.setItem(AUTH_KEY, `Basic ${encodedCredentials}`);
    if (userId) {
        sessionStorage.setItem(USER_ID_KEY, userId);
    } else {
        sessionStorage.removeItem(USER_ID_KEY);
    }
}

function getAuth() {
    return sessionStorage.getItem(AUTH_KEY);
}

async function getUserId() {
    const savedId = sessionStorage.getItem(USER_ID_KEY);
    if (savedId) return savedId;

    const response = await apiFetch('/auth/login', { method: 'POST' });
    if (!response.ok) return null;

    const user = await response.json();
    if (!user.id) return null;
    sessionStorage.setItem(USER_ID_KEY, user.id);
    return user.id;
}

function clearAuth() {
    sessionStorage.removeItem(AUTH_KEY);
    sessionStorage.removeItem(USER_ID_KEY);
}

async function signOut() {
    const response = await apiFetch('/auth/logout', {
        method: 'POST',
        redirectOn401: false
    });
    if (!response.ok && response.status !== 401) {
        throw new Error('Не удалось завершить сеанс');
    }
    clearAuth();
    window.location.replace('/login');
}

async function apiFetch(url, options = {}) {
    const {
        redirectOn401 = true,
        ...fetchOptions
    } = options;

    const headers = {
        'X-Requested-With': 'fetch',
        ...(fetchOptions.headers || {})
    };

    const auth = getAuth();
    if (auth && !headers['Authorization']) {
        headers['Authorization'] = auth;
    }

    const response = await fetch(url, {
        ...fetchOptions,
        headers
    });

    if (response.status === 401 && redirectOn401 && auth) {
        clearAuth();
        window.location.href = '/login';
    }

    return response;
}
