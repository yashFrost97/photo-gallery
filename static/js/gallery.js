// AWS S3 Photo Gallery JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // File input change handler - show file name
    const fileInput = document.getElementById('formFile');
    if (fileInput) {
        fileInput.addEventListener('change', function() {
            const fileName = this.files[0]?.name || 'No file chosen';
            const fileNameDisplay = document.getElementById('file-name-display');
            if (fileNameDisplay) {
                fileNameDisplay.textContent = fileName;
            }
        });
    }
    
    // Image preview on hover
    const photoCards = document.querySelectorAll('.photo-card');
    photoCards.forEach(card => {
        const img = card.querySelector('.photo-img');
        if (img) {
            // Store original dimensions
            const originalWidth = img.style.width;
            const originalHeight = img.style.height;
            
            // Add hover effect
            card.addEventListener('mouseenter', function() {
                img.style.transition = 'all 0.3s ease';
            });
            
            card.addEventListener('mouseleave', function() {
                img.style.width = originalWidth;
                img.style.height = originalHeight;
            });
        }
    });
    
    // Add animation to flash messages
    const flashMessages = document.querySelectorAll('.alert');
    flashMessages.forEach(message => {
        // Auto-dismiss flash messages after 5 seconds
        setTimeout(() => {
            const closeButton = message.querySelector('.btn-close');
            if (closeButton) {
                closeButton.click();
            }
        }, 5000);
    });
    
    // Add drag and drop functionality for file upload
    const uploadArea = document.querySelector('.upload-area');
    const fileInputElement = document.getElementById('formFile');
    
    if (uploadArea && fileInputElement) {
        ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
            uploadArea.addEventListener(eventName, preventDefaults, false);
        });
        
        function preventDefaults(e) {
            e.preventDefault();
            e.stopPropagation();
        }
        
        ['dragenter', 'dragover'].forEach(eventName => {
            uploadArea.addEventListener(eventName, highlight, false);
        });
        
        ['dragleave', 'drop'].forEach(eventName => {
            uploadArea.addEventListener(eventName, unhighlight, false);
        });
        
        function highlight() {
            uploadArea.classList.add('highlight');
        }
        
        function unhighlight() {
            uploadArea.classList.remove('highlight');
        }
        
        uploadArea.addEventListener('drop', handleDrop, false);
        
        function handleDrop(e) {
            const dt = e.dataTransfer;
            const files = dt.files;
            
            fileInputElement.files = files;
            
            // Trigger change event
            const event = new Event('change', { bubbles: true });
            fileInputElement.dispatchEvent(event);
        }
    }
});
