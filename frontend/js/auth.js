// Simple login/register helpers (demo — backend will replace this)

function logout() {
  if (confirm('Are you sure you want to logout?')) {
    window.location.href = '../index.html';
  }
}

// Auto-redirect if not logged in (optional, for demo)
// In real app, backend will handle sessions.