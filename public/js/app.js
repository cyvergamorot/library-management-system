// LibraryFlow - Modern Interactive JavaScript

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

// Main initialization function
function initializeApp() {
    setupAlertAnimations();
    setupScrollAnimations();
    setupCardHoverEffects();
    setupSearchEnhancements();
    setupFormValidation();
    setupTooltipsAndPopovers();
    setupLoanStatusUpdates();
    setupProgressiveEnhancements();
}

// Enhanced alert system with animations
function setupAlertAnimations() {
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach((alert, index) => {
        // Add staggered animation delay
        alert.style.animationDelay = `${index * 0.1}s`;
        
        // Auto-hide success alerts after 6 seconds
        if (alert.classList.contains('alert-success')) {
            setTimeout(() => {
                alert.style.transform = 'translateX(100%)';
                alert.style.opacity = '0';
                setTimeout(() => {
                    const bsAlert = new bootstrap.Alert(alert);
                    if (bsAlert) bsAlert.close();
                }, 300);
            }, 6000);
        }
        
        // Add click to dismiss functionality
        alert.addEventListener('click', function() {
            if (!this.querySelector('.btn-close')) {
                this.style.transform = 'translateY(-100%)';
                this.style.opacity = '0';
                setTimeout(() => {
                    const bsAlert = new bootstrap.Alert(this);
                    if (bsAlert) bsAlert.close();
                }, 300);
            }
        });
    });
}

// Scroll-based animations
function setupScrollAnimations() {
    const observerOptions = {
        root: null,
        rootMargin: '0px',
        threshold: 0.1
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-in');
            }
        });
    }, observerOptions);
    
    // Observe all cards and major elements
    const elementsToAnimate = document.querySelectorAll('.card, .feature-badge, .btn-lg');
    elementsToAnimate.forEach(el => {
        observer.observe(el);
    });
}

// Enhanced card hover effects
function setupCardHoverEffects() {
    const cards = document.querySelectorAll('.stats-card');
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-8px) scale(1.02)';
            this.style.transition = 'all 0.3s cubic-bezier(0.4, 0, 0.2, 1)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0) scale(1)';
        });
    });
}

// Enhanced search functionality
function setupSearchEnhancements() {
    const searchInputs = document.querySelectorAll('input[type="text"]');
    searchInputs.forEach(input => {
        // Add focus effects
        input.addEventListener('focus', function() {
            this.parentElement.classList.add('focused');
        });
        
        input.addEventListener('blur', function() {
            this.parentElement.classList.remove('focused');
        });
        
        // Add typing indicator
        let typingTimeout;
        input.addEventListener('input', function() {
            clearTimeout(typingTimeout);
            this.classList.add('typing');
            typingTimeout = setTimeout(() => {
                this.classList.remove('typing');
            }, 1000);
        });
    });
}

// Enhanced form validation
function setupFormValidation() {
    const forms = document.querySelectorAll('.needs-validation, form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            // Add loading state to submit button
            const submitBtn = this.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.classList.add('loading');
                submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Processing...';
            }
            
            if (!form.checkValidity()) {
                e.preventDefault();
                e.stopPropagation();
                
                // Reset button state
                if (submitBtn) {
                    submitBtn.classList.remove('loading');
                    submitBtn.innerHTML = submitBtn.dataset.originalText || 'Submit';
                }
            }
            form.classList.add('was-validated');
        });
        
        // Store original button text
        const submitBtn = form.querySelector('button[type="submit"]');
        if (submitBtn) {
            submitBtn.dataset.originalText = submitBtn.innerHTML;
        }
    });
}

// Enhanced tooltips and popovers
function setupTooltipsAndPopovers() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl, {
            trigger: 'hover focus',
            animation: true,
            delay: { show: 200, hide: 100 }
        });
    });

    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl, {
            trigger: 'click',
            animation: true,
            html: true
        });
    });
}
});

// Enhanced loan status updates
function setupLoanStatusUpdates() {
    updateLoanStatuses();
    // Update every minute
    setInterval(updateLoanStatuses, 60000);
}

// Progressive enhancement features
function setupProgressiveEnhancements() {
    // Add smooth scrolling
    const links = document.querySelectorAll('a[href^="#"]');
    links.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    
    // Add keyboard shortcuts
    document.addEventListener('keydown', function(e) {
        // Ctrl/Cmd + K for search
        if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
            e.preventDefault();
            const searchInput = document.querySelector('input[type="search"], input[name="search"]');
            if (searchInput) {
                searchInput.focus();
            }
        }
    });
    
    // Add floating back to top button
    createFloatingBackToTop();
    
    // Add loading states to navigation
    setupNavigationLoading();
}

// Create floating back to top button
function createFloatingBackToTop() {
    const backToTop = document.createElement('div');
    backToTop.className = 'floating-element';
    backToTop.innerHTML = '<i class="fas fa-arrow-up"></i>';
    backToTop.style.display = 'none';
    backToTop.title = 'Back to top';
    
    backToTop.addEventListener('click', function() {
        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    });
    
    document.body.appendChild(backToTop);
    
    // Show/hide on scroll
    window.addEventListener('scroll', function() {
        if (window.pageYOffset > 300) {
            backToTop.style.display = 'flex';
        } else {
            backToTop.style.display = 'none';
        }
    });
}

// Setup navigation loading states
function setupNavigationLoading() {
    const navLinks = document.querySelectorAll('.nav-link');
    navLinks.forEach(link => {
        link.addEventListener('click', function() {
            // Don't add loading to dropdown toggles or external links
            if (!this.hasAttribute('data-bs-toggle') && !this.href.includes('#')) {
                this.classList.add('loading');
                const originalHTML = this.innerHTML;
                this.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Loading...';
                
                // Reset after 3 seconds (fallback)
                setTimeout(() => {
                    this.classList.remove('loading');
                    this.innerHTML = originalHTML;
                }, 3000);
            }
        });
    });
}

// Enhanced loan status updates
function updateLoanStatuses() {
    const loanItems = document.querySelectorAll('[data-due-date]');
    const now = new Date();
    
    loanItems.forEach(item => {
        const dueDate = new Date(item.dataset.dueDate);
        const daysDiff = daysBetween(now, dueDate);
        
        // Clear existing classes
        item.classList.remove('loan-status-overdue', 'loan-status-due-soon', 'loan-status-active');
        
        if (dueDate < now) {
            item.classList.add('loan-status-overdue');
            const statusText = item.querySelector('.status-text');
            if (statusText) statusText.textContent = `${daysDiff} days overdue`;
        } else if (daysDiff <= 3) {
            item.classList.add('loan-status-due-soon');
            const statusText = item.querySelector('.status-text');
            if (statusText) statusText.textContent = `Due in ${daysDiff} days`;
        } else {
            item.classList.add('loan-status-active');
        }
    });
}

// Utility functions
function formatDate(dateString) {
    const options = { year: 'numeric', month: 'short', day: 'numeric' };
    return new Date(dateString).toLocaleDateString(undefined, options);
}

function daysBetween(date1, date2) {
    const oneDay = 24 * 60 * 60 * 1000;
    const firstDate = new Date(date1);
    const secondDate = new Date(date2);
    return Math.round(Math.abs((firstDate - secondDate) / oneDay));
}

// Utility functions
const Utils = {
    // Show loading spinner
    showLoading: function(element) {
        element.innerHTML = '<div class="text-center"><div class="spinner-border" role="status"><span class="visually-hidden">Loading...</span></div></div>';
    },
    
    // Show error message
    showError: function(message) {
        const alertDiv = document.createElement('div');
        alertDiv.className = 'alert alert-danger alert-dismissible fade show';
        alertDiv.innerHTML = `
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;
        
        const container = document.querySelector('.container');
        container.insertBefore(alertDiv, container.firstChild);
    },
    
    // Show success message
    showSuccess: function(message) {
        const alertDiv = document.createElement('div');
        alertDiv.className = 'alert alert-success alert-dismissible fade show';
        alertDiv.innerHTML = `
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;
        
        const container = document.querySelector('.container');
        container.insertBefore(alertDiv, container.firstChild);
    }
};
