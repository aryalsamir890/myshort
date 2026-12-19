async function apiFetch(url, options = {}) {
  const send = () => fetch(url, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {}),
      Authorization: "Bearer " + localStorage.getItem("access"),
    },
  });

  let res = await send();

  if (res.status === 401) {
    const refreshed = await refreshAccess();
    if (!refreshed) {
      logout();
      return res;
    }
    res = await send();          // retry once with the new token
    if (res.status === 401) {
      logout();
    }
  }

  return res;
}

async function refreshAccess() {
  const refresh = localStorage.getItem("refresh");
  if (!refresh) return false;

  const res = await fetch("/auth/jwt/refresh/", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ refresh }),
  });

  if (!res.ok) return false;

  const data = await res.json();
  localStorage.setItem("access", data.access);
  if (data.refresh) {
    localStorage.setItem("refresh", data.refresh);   // only when rotation is on
  }
  return true;
}

function logout() {
  localStorage.removeItem("access");
  localStorage.removeItem("refresh");
  window.location.href = "/auth/login/";
}

function buildShortUrl(code) {
  return window.location.origin + "/" + code;
}
