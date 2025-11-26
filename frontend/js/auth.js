class AuthManager {
    constructor() {
        this.currentUser = null;
        this.initAuthListener();
    }

    initAuthListener() {
        firebaseAuth.onAuthStateChanged((user) => {
            this.currentUser = user;
            if (user) {
                console.log('Utilisateur connecté:', user.email);
                this.redirectToDashboard();
            } else {
                console.log('Utilisateur déconnecté');
                this.redirectToLogin();
            }
        });
    }

    async login(email, password) {
        try {
            const userCredential = await firebaseAuth.signInWithEmailAndPassword(email, password);
            return { success: true, user: userCredential.user };
        } catch (error) {
            return { success: false, error: error.message };
        }
    }

    async register(email, password, fullName) {
        try {
            const userCredential = await firebaseAuth.createUserWithEmailAndPassword(email, password);
            await userCredential.user.updateProfile({
                displayName: fullName
            });
            return { success: true, user: userCredential.user };
        } catch (error) {
            return { success: false, error: error.message };
        }
    }

    async logout() {
        try {
            await firebaseAuth.signOut();
            return { success: true };
        } catch (error) {
            return { success: false, error: error.message };
        }
    }

    getCurrentUser() {
        return this.currentUser;
    }

    async getAuthToken() {
        if (this.currentUser) {
            return await this.currentUser.getIdToken();
        }
        return null;
    }

    redirectToDashboard() {
        if (window.location.pathname !== '/dashboard.html') {
            window.location.href = 'dashboard.html';
        }
    }

    redirectToLogin() {
        if (window.location.pathname !== '/login.html' && 
            window.location.pathname !== '/index.html' &&
            !window.location.pathname.includes('register')) {
            window.location.href = 'login.html';
        }
    }
}

// Instance globale
window.authManager = new AuthManager();