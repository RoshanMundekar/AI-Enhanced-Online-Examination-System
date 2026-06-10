/**
 * AI-Enhanced Online Examination System
 * Global JavaScript Utilities
 */

'use strict';

// ── Toast Notification System ─────────────────────────────────────────────────

(function initToastContainer() {
    const container = document.createElement('div');
    container.id = 'toastContainer';
    document.body.appendChild(container);
})();

function showToast(message, type = 'info', duration = 4000) {
    const container = document.getElementById('toastContainer');
    const toast = document.createElement('div');
    toast.className = `toast-msg toast-${type}`;

    const icons = {
        success: 'bi-check-circle-fill',
        danger: 'bi-exclamation-triangle-fill',
        warning: 'bi-exclamation-circle-fill',
        info: 'bi-info-circle-fill',
    };

    toast.innerHTML = `<i class="bi ${icons[type] || icons.info} me-2"></i>${message}`;
    toast.onclick = () => toast.remove();
    container.appendChild(toast);

    setTimeout(() => {
        toast.style.transition = 'opacity 0.4s';
        toast.style.opacity = '0';
        setTimeout(() => toast.remove(), 400);
    }, duration);
}


// ── Authenticated API Fetch ────────────────────────────────────────────────────

async function apiFetch(url, options = {}) {
    /**
     * Wrapper around fetch that:
     *  1. Reads access_token from cookie (browser) or localStorage (fallback)
     *  2. Sets Content-Type to JSON by default
     *  3. Handles 401 by redirecting to login
     */
    const token = getAccessToken();
    const headers = {
        'Content-Type': 'application/json',
        ...(options.headers || {}),
    };
    if (token) {
        headers['Authorization'] = `Bearer ${token}`;
    }

    const response = await fetch(url, {
        credentials: 'include',
        ...options,
        headers,
    });

    if (response.status === 401) {
        localStorage.removeItem('access_token');
        window.location.href = '/login';
        throw new Error('Unauthorized — redirecting to login');
    }

    return response;
}

function getAccessToken() {
    // Prefer cookie (set by backend on login), fall back to localStorage
    const cookie = document.cookie
        .split('; ')
        .find(row => row.startsWith('access_token='));
    if (cookie) return cookie.split('=')[1];
    return localStorage.getItem('access_token');
}


// ── Sidebar Toggle ────────────────────────────────────────────────────────────

document.addEventListener('DOMContentLoaded', function() {
    const toggleBtn = document.getElementById('sidebarToggle');
    const sidebar = document.getElementById('sidebar-wrapper');

    if (toggleBtn && sidebar) {
        toggleBtn.addEventListener('click', function() {
            if (window.innerWidth <= 768) {
                sidebar.classList.toggle('mobile-open');
            } else {
                sidebar.classList.toggle('collapsed');
            }
        });

        // Close sidebar on mobile when clicking outside
        document.addEventListener('click', function(e) {
            if (window.innerWidth <= 768 &&
                !sidebar.contains(e.target) &&
                e.target !== toggleBtn &&
                !toggleBtn.contains(e.target)) {
                sidebar.classList.remove('mobile-open');
            }
        });
    }
});


// ── Confirm Dialogs ───────────────────────────────────────────────────────────

function confirmAction(message, callback) {
    if (confirm(message)) callback();
}


// ── Format Utilities ──────────────────────────────────────────────────────────

function formatDate(isoString) {
    if (!isoString) return '—';
    return new Date(isoString).toLocaleDateString('en-IN', {
        day: '2-digit', month: 'short', year: 'numeric',
    });
}

function formatDateTime(isoString) {
    if (!isoString) return '—';
    return new Date(isoString).toLocaleString('en-IN', {
        day: '2-digit', month: 'short', year: 'numeric',
        hour: '2-digit', minute: '2-digit',
    });
}

function formatDuration(seconds) {
    if (!seconds) return '—';
    const m = Math.floor(seconds / 60);
    const s = seconds % 60;
    return `${m}m ${s}s`;
}


// ── CSRF Protection ───────────────────────────────────────────────────────────

function getCSRFToken() {
    const cookie = document.cookie
        .split('; ')
        .find(row => row.startsWith('csrftoken='));
    return cookie ? cookie.split('=')[1] : '';
}


// ── Grade Color Helper ────────────────────────────────────────────────────────

function gradeColor(grade) {
    const map = {
        'A+': 'success', 'A': 'success', 'B+': 'info', 'B': 'info',
        'C': 'warning', 'D': 'warning', 'F': 'danger',
    };
    return map[grade] || 'secondary';
}


// ── Auto-refresh notifications ────────────────────────────────────────────────

async function refreshNotificationCount() {
    try {
        const res = await apiFetch('/api/auth/me');
        if (res.ok) {
            // Notification count is rendered server-side; just refresh badge if needed
        }
    } catch(e) {}
}


// ── Prevent form double submission ────────────────────────────────────────────

document.addEventListener('DOMContentLoaded', function() {
    document.querySelectorAll('form').forEach(form => {
        form.addEventListener('submit', function() {
            const submitBtn = form.querySelector('[type="submit"]');
            if (submitBtn && !submitBtn.dataset.nolock) {
                setTimeout(() => { submitBtn.disabled = true; }, 0);
                setTimeout(() => { submitBtn.disabled = false; }, 5000);
            }
        });
    });
});


// ── Active nav link highlighting ─────────────────────────────────────────────

document.addEventListener('DOMContentLoaded', function() {
    const currentPath = window.location.pathname;
    document.querySelectorAll('.list-group-item-action').forEach(link => {
        const href = link.getAttribute('href');
        if (href && currentPath === href) {
            link.classList.add('active-nav');
        }
    });
});
