import os
import re

base_dir = "/Users/hkmac/Downloads/kings_demo_website updated"

with open(os.path.join(base_dir, "index.html"), "r") as f:
    html = f.read()

# Replace relative paths to absolute for root domain
html = html.replace('href="./style.css"', 'href="/style.css"')
html = html.replace('src="./main.js"', 'src="/main.js"')
html = html.replace('href="/"', 'href="/"')

# Extract top and bottom
match = re.search(r'(<main class="main-content">).*?(</main>)', html, re.DOTALL)
if not match:
    print("Could not find main content")
    exit(1)

top = html[:match.start(1) + len(match.group(1))]
bottom = html[match.end(2) - len(match.group(2)):]

auth_css = """
<style>
.auth-page-container {
    min-height: 80vh;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 40px 20px;
    background-color: var(--bg-secondary);
}
.auth-box {
    background-color: var(--bg-primary);
    border-radius: 12px;
    width: 100%;
    max-width: 480px;
    padding: 40px;
    box-shadow: var(--shadow-lg);
    border: 1px solid var(--border-color);
}
.auth-header {
    text-align: center;
    margin-bottom: 30px;
}
.auth-header h2 {
    font-family: var(--font-display);
    font-size: 24px;
    color: var(--color-primary);
    margin-bottom: 10px;
}
.auth-header p {
    color: var(--text-muted);
    font-size: 14px;
}
.auth-tabs {
    display: flex;
    border-bottom: 1px solid var(--border-color);
    margin-bottom: 25px;
}
.auth-tab {
    flex: 1;
    text-align: center;
    padding: 12px 0;
    font-weight: 700;
    color: var(--text-muted);
    cursor: pointer;
    border-bottom: 2px solid transparent;
    transition: var(--transition-smooth);
}
.auth-tab.active {
    color: var(--color-primary);
    border-bottom-color: var(--color-primary);
}
.auth-form-group {
    margin-bottom: 18px;
}
.auth-form-group label {
    display: block;
    font-size: 12px;
    font-weight: 700;
    color: var(--text-main);
    margin-bottom: 6px;
    text-transform: uppercase;
}
.auth-form-group input, .auth-form-group select {
    width: 100%;
    border: 1px solid var(--border-color);
    border-radius: 6px;
    padding: 12px 14px;
    font-size: 14px;
    outline: none;
    font-family: var(--font-primary);
    background-color: transparent;
    color: var(--text-main);
}
.auth-form-group input:focus, .auth-form-group select:focus {
    border-color: var(--color-accent);
}
.auth-options {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 13px;
    margin-bottom: 20px;
}
.auth-options a {
    color: var(--color-gold);
    font-weight: 600;
}
.auth-options a:hover {
    text-decoration: underline;
}
.btn-auth {
    width: 100%;
    padding: 14px;
    font-size: 15px;
    font-weight: 700;
    background-color: var(--color-primary);
    color: #FFFFFF;
    border: none;
    border-radius: 6px;
    cursor: pointer;
    transition: var(--transition-smooth);
    margin-bottom: 15px;
}
.btn-auth:hover {
    background-color: var(--color-accent);
}
.social-login-container {
    margin-top: 25px;
    text-align: center;
}
.social-login-divider {
    position: relative;
    margin-bottom: 20px;
}
.social-login-divider::before {
    content: '';
    position: absolute;
    top: 50%;
    left: 0;
    right: 0;
    height: 1px;
    background-color: var(--border-color);
    z-index: 1;
}
.social-login-divider span {
    background-color: var(--bg-primary);
    padding: 0 10px;
    color: var(--text-muted);
    font-size: 12px;
    position: relative;
    z-index: 2;
}
.btn-social {
    width: 100%;
    padding: 12px;
    margin-bottom: 10px;
    border: 1px solid var(--border-color);
    border-radius: 6px;
    background-color: transparent;
    color: var(--text-main);
    font-weight: 600;
    font-size: 14px;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    transition: var(--transition-smooth);
}
.btn-social:hover {
    background-color: var(--bg-secondary);
}
.btn-social i {
    width: 18px;
    height: 18px;
}
.hidden {
    display: none;
}
.auth-switch-link {
    text-align: center;
    margin-top: 15px;
    font-size: 14px;
}
.auth-switch-link a {
    color: var(--color-primary);
    font-weight: 700;
    cursor: pointer;
}
</style>
"""

# HTML for User Auth (/auth)
user_auth_content = auth_css + """
<div class="auth-page-container">
    <div class="auth-box">
        <div class="auth-header">
            <h2>User Authentication</h2>
            <p>Sign in to your account or create a new one.</p>
        </div>
        
        <div class="auth-tabs">
            <div class="auth-tab active" id="tab-login" onclick="switchTab('login')">Login</div>
            <div class="auth-tab" id="tab-signup" onclick="switchTab('signup')">Sign Up</div>
        </div>

        <div id="form-login">
            <form onsubmit="event.preventDefault(); alert('Login successful');">
                <div class="auth-form-group">
                    <label>Email Address</label>
                    <input type="email" placeholder="name@example.com" required>
                </div>
                <div class="auth-form-group">
                    <label>Password</label>
                    <input type="password" placeholder="••••••••" required>
                </div>
                <div class="auth-options">
                    <label><input type="checkbox"> Remember me</label>
                    <a href="#">Forgot Password?</a>
                </div>
                <button type="submit" class="btn-auth">Login</button>
            </form>
            
            <div class="auth-switch-link">
                Don't have an account? <a onclick="switchTab('signup')">Sign Up</a>
            </div>

            <div class="social-login-container">
                <div class="social-login-divider"><span>OR CONTINUE WITH</span></div>
                <button class="btn-social"><i data-lucide="chrome"></i> Continue with Google</button>
                <button class="btn-social"><i data-lucide="apple"></i> Continue with Apple</button>
                <button class="btn-social"><i data-lucide="facebook"></i> Continue with Facebook</button>
                <button class="btn-social"><i data-lucide="linkedin"></i> Continue with LinkedIn</button>
            </div>
        </div>

        <div id="form-signup" class="hidden">
            <form onsubmit="event.preventDefault(); alert('Account created');">
                <div class="auth-form-group">
                    <label>Username</label>
                    <input type="text" placeholder="Choose a username" required>
                </div>
                <div class="auth-form-group">
                    <label>Email Address</label>
                    <input type="email" placeholder="name@example.com" required>
                </div>
                <div class="auth-form-group">
                    <label>Phone Number (Optional)</label>
                    <input type="tel" placeholder="+91 xxxxx xxxxx">
                </div>
                <div style="display: flex; gap: 15px;">
                    <div class="auth-form-group" style="flex: 1;">
                        <label>State</label>
                        <input type="text" placeholder="State" required>
                    </div>
                    <div class="auth-form-group" style="flex: 1;">
                        <label>District</label>
                        <input type="text" placeholder="District" required>
                    </div>
                </div>
                <div class="auth-form-group">
                    <label>Password</label>
                    <input type="password" placeholder="••••••••" required>
                </div>
                <div class="auth-form-group">
                    <label>Confirm Password</label>
                    <input type="password" placeholder="••••••••" required>
                </div>
                <button type="submit" class="btn-auth">Create Account</button>
            </form>
            
            <div class="auth-switch-link">
                Already have an account? <a onclick="switchTab('login')">Login</a>
            </div>
        </div>
    </div>
</div>
<script>
function switchTab(tab) {
    if(tab === 'login') {
        document.getElementById('tab-login').classList.add('active');
        document.getElementById('tab-signup').classList.remove('active');
        document.getElementById('form-login').classList.remove('hidden');
        document.getElementById('form-signup').classList.add('hidden');
    } else {
        document.getElementById('tab-signup').classList.add('active');
        document.getElementById('tab-login').classList.remove('active');
        document.getElementById('form-signup').classList.remove('hidden');
        document.getElementById('form-login').classList.add('hidden');
    }
}
</script>
"""

# HTML for Admin Login (/admin-login)
admin_auth_content = auth_css + """
<div class="auth-page-container">
    <div class="auth-box">
        <div class="auth-header">
            <h2>Admin Login</h2>
            <p>Secure login for administrative access.</p>
        </div>
        
        <div id="form-login">
            <form onsubmit="event.preventDefault(); alert('Admin Login successful'); window.location.href='/';">
                <div class="auth-form-group">
                    <label>Email Address</label>
                    <input type="email" placeholder="admin@example.com" required>
                </div>
                <div class="auth-form-group">
                    <label>Password</label>
                    <input type="password" placeholder="••••••••" required>
                </div>
                <div class="auth-options" style="justify-content: flex-end;">
                    <a href="#">Forgot Password?</a>
                </div>
                <button type="submit" class="btn-auth">Login</button>
            </form>
        </div>
    </div>
</div>
"""

# HTML for Super Admin Login (/super-admin-login)
super_admin_auth_content = auth_css + """
<div class="auth-page-container">
    <div class="auth-box">
        <div class="auth-header">
            <h2>Ultra Super Admin Login</h2>
            <p>System-level administrative access.</p>
        </div>
        
        <div id="form-login">
            <form onsubmit="event.preventDefault(); alert('Super Admin Login successful'); window.location.href='/';">
                <div class="auth-form-group">
                    <label>Email Address</label>
                    <input type="email" placeholder="superadmin@example.com" required>
                </div>
                <div class="auth-form-group">
                    <label>Password</label>
                    <input type="password" placeholder="••••••••" required>
                </div>
                <div class="auth-options" style="justify-content: flex-end;">
                    <a href="#">Forgot Password?</a>
                </div>
                <button type="submit" class="btn-auth">Login</button>
            </form>
        </div>
    </div>
</div>
"""

def write_page(folder, content):
    with open(os.path.join(base_dir, folder, "index.html"), "w") as f:
        f.write(top + content + bottom)

write_page("auth", user_auth_content)
write_page("admin-login", admin_auth_content)
write_page("super-admin-login", super_admin_auth_content)

print("Auth pages generated successfully")
