
const AUTH_KEY = 'auth';

function saveAuth(login, password) {
    const credentials = `${login}:${password}`;

    const encodedCredentials = btoa(
        new TextEncoder()
            .encode(credentials)
            .reduce((data, byte) => data + String.fromCharCode(byte), '')
    );

    sessionStorage.setItem(AUTH_KEY, `Basic ${encodedCredentials}`);
}

function getAuth() {
    return sessionStorage.getItem(AUTH_KEY);
}

function clearAuth() {
    sessionStorage.removeItem(AUTH_KEY);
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
