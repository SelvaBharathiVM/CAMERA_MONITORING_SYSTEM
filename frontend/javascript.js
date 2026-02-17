// Minimal AI Agent Camera Monitoring Dashboard
const API_URL = 'http://127.0.0.1:5000/camera-status';
const REFRESH_INTERVAL = 5000;

class CameraDashboard {
    constructor() {
        this.currentData = null;
        this.autoRefresh = true;
        this.theme = localStorage.getItem('theme') || 'dark';
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.applyTheme();
        this.startAutoRefresh();
        this.animateStats();
    }

    setupEventListeners() {
        // Theme toggle
        document.getElementById('themeToggle').addEventListener('click', () => {
            this.toggleTheme();
        });

        // Discover cameras button
        document.getElementById('discoverBtn')?.addEventListener('click', () => {
            this.discoverCameras();
        });

        // Refresh button
        document.getElementById('refreshBtn')?.addEventListener('click', () => {
            this.fetchCameraStatus();
        });
    }

    toggleTheme() {
        this.theme = this.theme === 'dark' ? 'light' : 'dark';
        this.applyTheme();
        localStorage.setItem('theme', this.theme);
    }

    applyTheme() {
        document.documentElement.setAttribute('data-theme', this.theme);
        const themeIcon = document.querySelector('.theme-toggle i');
        if (this.theme === 'dark') {
            themeIcon.className = 'fas fa-moon';
            themeIcon.parentElement.title = 'Switch to light mode';
        } else {
            themeIcon.className = 'fas fa-sun';
            themeIcon.parentElement.title = 'Switch to dark mode';
        }
    }

    async fetchCameraStatus() {
        try {
            const response = await fetch(API_URL);
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            const data = await response.json();
            this.currentData = data;
            this.updateUI(data);
            return data;
        } catch (error) {
            console.error('Error fetching camera status:', error);
            return null;
        }
    }

    updateUI(data) {
        // Update stats
        this.updateStats(data);
        
        // Update camera list
        this.updateCameraList(data);
        
        // Update top navigation status
        this.updateTopNavStatus(data);
    }

    updateStats(data) {
        const onlineCount = data.cameras.filter(cam => cam.status === 'ONLINE').length;
        const offlineCount = data.cameras.filter(cam => cam.status === 'OFFLINE').length;
        const totalCount = data.cameras.length;

        // Update large stats cards
        this.animateCounter('large-online-count', onlineCount);
        this.animateCounter('large-offline-count', offlineCount);
        this.animateCounter('large-total-count', totalCount);

        // Update top nav stats
        document.getElementById('online-count').textContent = onlineCount;
        document.getElementById('offline-count').textContent = offlineCount;
        document.getElementById('total-count').textContent = totalCount;
    }

    animateCounter(elementId, targetValue) {
        const element = document.getElementById(elementId);
        if (!element) return;
        
        const startValue = parseInt(element.textContent) || 0;
        const duration = 800;
        const startTime = performance.now();

        const animate = (currentTime) => {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);
            const currentValue = Math.floor(startValue + (targetValue - startValue) * progress);
            
            element.textContent = currentValue;
            
            if (progress < 1) {
                requestAnimationFrame(animate);
            } else {
                element.textContent = targetValue;
            }
        };
        
        requestAnimationFrame(animate);
    }

    animateStats() {
        // Add initial animations to stat cards
        const statCards = document.querySelectorAll('.main-stat-card');
        statCards.forEach((card, index) => {
            setTimeout(() => {
                card.style.opacity = '0';
                card.style.transform = 'translateY(20px)';
                setTimeout(() => {
                    card.style.transition = 'all 0.5s ease';
                    card.style.opacity = '1';
                    card.style.transform = 'translateY(0)';
                }, 100);
            }, index * 100);
        });
    }

    updateCameraList(data) {
        const container = document.getElementById('cameras-container');
        container.innerHTML = '';

        if (!data.cameras || data.cameras.length === 0) {
            container.innerHTML = `
                <div class="camera-item">
                    <div class="camera-name">No cameras configured</div>
                    <div class="camera-status offline">Unknown</div>
                </div>
            `;
            return;
        }

        data.cameras.forEach(camera => {
            const cameraItem = document.createElement('div');
            cameraItem.className = 'camera-item';
            cameraItem.innerHTML = `
                <div class="camera-name" title="${camera.location}">
                    ${camera.location}
                </div>
                <div class="camera-status ${camera.status.toLowerCase()}" title="${camera.status} - Last checked: ${camera.last_checked}">
                    ${camera.status}
                </div>
            `;
            container.appendChild(cameraItem);
        });
    }

    updateTopNavStatus(data) {
        const onlineCount = data.cameras.filter(cam => cam.status === 'ONLINE').length;
        const offlineCount = data.cameras.filter(cam => cam.status === 'OFFLINE').length;
        const totalCount = data.cameras.length;

        document.getElementById('online-count').textContent = onlineCount;
        document.getElementById('offline-count').textContent = offlineCount;
        document.getElementById('total-count').textContent = totalCount;
    }

    startAutoRefresh() {
        this.fetchCameraStatus();
        
        this.refreshInterval = setInterval(() => {
            if (this.autoRefresh) {
                this.fetchCameraStatus();
            }
        }, REFRESH_INTERVAL);
    }
}

// Initialize the dashboard when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new CameraDashboard();
});

// Export for potential use in other modules
window.CameraDashboard = CameraDashboard;