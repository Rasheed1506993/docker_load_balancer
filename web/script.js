// Configuration
const LOAD_BALANCER_URL = 'http://localhost:8080/login';

// DOM Elements
const loginForm = document.getElementById('loginForm');
const submitBtn = document.getElementById('submitBtn');
const alertBox = document.getElementById('alert');
const alertMessage = document.getElementById('alertMessage');
const serverInfo = document.getElementById('serverInfo');
const serverDetails = document.getElementById('serverDetails');
const usernameInput = document.getElementById('username');
const passwordInput = document.getElementById('password');

// Event Listeners
loginForm.addEventListener('submit', handleLogin);

// Prevent form submission on Enter in input fields (optional)
usernameInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        e.preventDefault();
        passwordInput.focus();
    }
});

/**
 * Handle login form submission
 * @param {Event} e - Form submit event
 */
async function handleLogin(e) {
    e.preventDefault();
    
    // Get form data
    const username = usernameInput.value.trim();
    const password = passwordInput.value.trim();
    
    // Validate inputs
    if (!username || !password) {
        showAlert('الرجاء إدخال اسم المستخدم وكلمة المرور', 'error');
        return;
    }
    
    // Show loading state
    setLoadingState(true);
    hideAlert();
    hideServerInfo();
    
    try {
        // Send login request to load balancer
        const response = await fetch(LOAD_BALANCER_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                username: username,
                password: password
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            // Success
            showAlert('تم تسجيل الدخول بنجاح!', 'success');
            displayServerInfo(data);
            
            // Optional: Reset form after successful login
            setTimeout(() => {
                loginForm.reset();
            }, 2000);
        } else {
            // Error from server
            showAlert(data.error || 'حدث خطأ أثناء تسجيل الدخول', 'error');
        }
    } catch (error) {
        // Network or other error
        console.error('Login error:', error);
        showAlert('فشل الاتصال بالخادم. تأكد من تشغيل Load Balancer على المنفذ 8080', 'error');
    } finally {
        setLoadingState(false);
    }
}

/**
 * Set loading state for submit button
 * @param {boolean} isLoading - Loading state
 */
function setLoadingState(isLoading) {
    if (isLoading) {
        submitBtn.disabled = true;
        submitBtn.classList.add('loading');
        submitBtn.querySelector('.btn-text').textContent = 'جاري تسجيل الدخول...';
    } else {
        submitBtn.disabled = false;
        submitBtn.classList.remove('loading');
        submitBtn.querySelector('.btn-text').textContent = 'تسجيل الدخول';
    }
}

/**
 * Show alert message
 * @param {string} message - Alert message
 * @param {string} type - Alert type (success or error)
 */
function showAlert(message, type = 'error') {
    alertMessage.textContent = message;
    alertBox.className = `alert ${type}`;
    alertBox.style.display = 'flex';
    
    // Auto-hide after 5 seconds
    setTimeout(() => {
        hideAlert();
    }, 5000);
}

/**
 * Hide alert message
 */
function hideAlert() {
    alertBox.style.display = 'none';
}

/**
 * Display server information
 * @param {Object} data - Server response data
 */
function displayServerInfo(data) {
    let infoHTML = '';
    
    if (data.message) {
        infoHTML += `<p><strong>الرسالة:</strong> ${data.message}</p>`;
    }
    
    if (data.server) {
        infoHTML += `<p><strong>الخادم:</strong> ${data.server}</p>`;
    }
    
    if (data.port) {
        infoHTML += `<p><strong>المنفذ:</strong> ${data.port}</p>`;
    }
    
    if (data.timestamp) {
        const date = new Date(data.timestamp);
        infoHTML += `<p><strong>الوقت:</strong> ${date.toLocaleString('ar-SA')}</p>`;
    }
    
    if (data.username) {
        infoHTML += `<p><strong>المستخدم:</strong> ${data.username}</p>`;
    }
    
    serverDetails.innerHTML = infoHTML;
    serverInfo.style.display = 'block';
}

/**
 * Hide server information
 */
function hideServerInfo() {
    serverInfo.style.display = 'none';
}

// Add input validation feedback
usernameInput.addEventListener('input', () => {
    validateInput(usernameInput);
});

passwordInput.addEventListener('input', () => {
    validateInput(passwordInput);
});

/**
 * Validate input field
 * @param {HTMLInputElement} input - Input element
 */
function validateInput(input) {
    if (input.value.trim() === '') {
        input.style.borderColor = 'var(--border-color)';
    } else {
        input.style.borderColor = 'var(--success-color)';
    }
}

// Add smooth scroll to top on page load
window.addEventListener('load', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
});

// Add keyboard shortcut (Ctrl+Enter to submit)
document.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'Enter') {
        loginForm.dispatchEvent(new Event('submit'));
    }
});

// Console welcome message
console.log('%c🚀 Load Balancer Demo', 'color: #6366f1; font-size: 20px; font-weight: bold;');
console.log('%cWeighted Round Robin Algorithm', 'color: #ec4899; font-size: 14px;');
console.log('%cMade with ❤️ for Cloud Computing Course', 'color: #10b981; font-size: 12px;');
