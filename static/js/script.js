/**
 * Hotel Booking System - Custom JavaScript
 * Client-side interactivity and validation
 */

// ============================================================================
// Document Ready
// ============================================================================

$(document).ready(function() {
    // Initialize all components
    initAlerts();
    initTooltips();
    initFormValidation();
    initDatePickers();
    initConfirmDialogs();
});

// ============================================================================
// Alert Auto-dismiss
// ============================================================================

function initAlerts() {
    // Auto-dismiss alerts after 5 seconds
    $('.alert').each(function() {
        const alert = $(this);
        setTimeout(function() {
            alert.fadeOut('slow', function() {
                $(this).remove();
            });
        }, 5000);
    });
}

// ============================================================================
// Bootstrap Tooltips
// ============================================================================

function initTooltips() {
    // Enable Bootstrap tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

// ============================================================================
// Form Validation
// ============================================================================

function initFormValidation() {
    // Bootstrap form validation
    var forms = document.querySelectorAll('.needs-validation');
    
    Array.prototype.slice.call(forms).forEach(function (form) {
        form.addEventListener('submit', function (event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        }, false);
    });

    // Email validation
    $('input[type="email"]').on('blur', function() {
        const email = $(this).val();
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        
        if (email && !emailRegex.test(email)) {
            $(this).addClass('is-invalid');
            if (!$(this).next('.invalid-feedback').length) {
                $(this).after('<div class="invalid-feedback">Please enter a valid email address.</div>');
            }
        } else {
            $(this).removeClass('is-invalid');
            $(this).next('.invalid-feedback').remove();
        }
    });

    // Password strength indicator
    $('input[type="password"][name="password"]').on('keyup', function() {
        const password = $(this).val();
        const strength = calculatePasswordStrength(password);
        updatePasswordStrengthIndicator($(this), strength);
    });
}

// ============================================================================
// Password Strength Calculator
// ============================================================================

function calculatePasswordStrength(password) {
    let strength = 0;
    
    if (password.length >= 6) strength++;
    if (password.length >= 10) strength++;
    if (/[a-z]/.test(password) && /[A-Z]/.test(password)) strength++;
    if (/\d/.test(password)) strength++;
    if (/[^a-zA-Z\d]/.test(password)) strength++;
    
    return strength;
}

function updatePasswordStrengthIndicator(input, strength) {
    // Remove existing indicator
    input.siblings('.password-strength').remove();
    
    if (input.val().length === 0) return;
    
    let strengthText = '';
    let strengthClass = '';
    
    if (strength < 2) {
        strengthText = 'Weak';
        strengthClass = 'text-danger';
    } else if (strength < 4) {
        strengthText = 'Medium';
        strengthClass = 'text-warning';
    } else {
        strengthText = 'Strong';
        strengthClass = 'text-success';
    }
    
    input.after(`<small class="form-text password-strength ${strengthClass}">Password strength: ${strengthText}</small>`);
}

// ============================================================================
// Date Pickers
// ============================================================================

function initDatePickers() {
    // Set minimum date to today for all date inputs
    const today = new Date().toISOString().split('T')[0];
    $('input[type="date"]').attr('min', today);
}

// ============================================================================
// Confirm Dialogs
// ============================================================================

function initConfirmDialogs() {
    // Add confirmation to delete buttons
    $('.btn-danger[type="submit"]').on('click', function(e) {
        if (!$(this).closest('form').attr('onsubmit')) {
            if (!confirm('Are you sure you want to perform this action?')) {
                e.preventDefault();
                return false;
            }
        }
    });
}

// ============================================================================
// Price Calculator
// ============================================================================

function calculateBookingPrice(pricePerNight, checkIn, checkOut) {
    const startDate = new Date(checkIn);
    const endDate = new Date(checkOut);
    const timeDiff = endDate - startDate;
    const nights = Math.ceil(timeDiff / (1000 * 60 * 60 * 24));
    
    if (nights <= 0) return 0;
    
    return {
        nights: nights,
        totalPrice: nights * pricePerNight
    };
}

// ============================================================================
// Form Data Validation
// ============================================================================

function validateBookingForm(checkIn, checkOut, guests, maxCapacity) {
    const errors = [];
    
    // Validate dates
    const startDate = new Date(checkIn);
    const endDate = new Date(checkOut);
    const today = new Date();
    today.setHours(0, 0, 0, 0);
    
    if (startDate < today) {
        errors.push('Check-in date cannot be in the past.');
    }
    
    if (endDate <= startDate) {
        errors.push('Check-out date must be after check-in date.');
    }
    
    // Validate guests
    if (guests < 1) {
        errors.push('Number of guests must be at least 1.');
    }
    
    if (guests > maxCapacity) {
        errors.push(`Number of guests cannot exceed ${maxCapacity}.`);
    }
    
    return errors;
}

// ============================================================================
// Display Validation Errors
// ============================================================================

function displayValidationErrors(errors) {
    if (errors.length === 0) return;
    
    let errorHtml = '<div class="alert alert-danger alert-dismissible fade show" role="alert">';
    errorHtml += '<strong>Please fix the following errors:</strong><ul class="mb-0 mt-2">';
    
    errors.forEach(error => {
        errorHtml += `<li>${error}</li>`;
    });
    
    errorHtml += '</ul>';
    errorHtml += '<button type="button" class="btn-close" data-bs-dismiss="alert"></button>';
    errorHtml += '</div>';
    
    // Insert at top of form
    $('.card-body form').prepend(errorHtml);
    
    // Scroll to top
    $('html, body').animate({
        scrollTop: $('.alert-danger').offset().top - 100
    }, 500);
}

// ============================================================================
// AJAX Functions
// ============================================================================

function checkRoomAvailability(roomId, checkIn, checkOut, callback) {
    // This would make an AJAX call to check availability
    // For now, this is a placeholder
    $.ajax({
        url: '/api/check-availability',
        method: 'POST',
        data: {
            room_id: roomId,
            check_in: checkIn,
            check_out: checkOut
        },
        success: function(response) {
            callback(response.available);
        },
        error: function() {
            callback(false);
        }
    });
}

// ============================================================================
// Utility Functions
// ============================================================================

function formatCurrency(amount) {
    return '$' + parseFloat(amount).toFixed(2);
}

function formatDate(dateString) {
    const date = new Date(dateString);
    const options = { year: 'numeric', month: 'long', day: 'numeric' };
    return date.toLocaleDateString('en-US', options);
}

function showLoading(button) {
    const originalText = button.html();
    button.data('original-text', originalText);
    button.html('<span class="spinner-border spinner-border-sm me-2"></span>Loading...');
    button.prop('disabled', true);
}

function hideLoading(button) {
    const originalText = button.data('original-text');
    button.html(originalText);
    button.prop('disabled', false);
}

// ============================================================================
// Search and Filter Functions
// ============================================================================

function filterRooms() {
    const roomType = $('#room_type').val();
    const minPrice = parseFloat($('#min_price').val()) || 0;
    const maxPrice = parseFloat($('#max_price').val()) || Infinity;
    
    $('.room-card').each(function() {
        const card = $(this);
        const cardType = card.data('room-type');
        const cardPrice = parseFloat(card.data('price'));
        
        let show = true;
        
        if (roomType && cardType !== roomType) show = false;
        if (cardPrice < minPrice || cardPrice > maxPrice) show = false;
        
        if (show) {
            card.parent().fadeIn();
        } else {
            card.parent().fadeOut();
        }
    });
}

// ============================================================================
// Table Sorting
// ============================================================================

function sortTable(table, column, order) {
    const tbody = table.find('tbody');
    const rows = tbody.find('tr').toArray();
    
    rows.sort(function(a, b) {
        const aValue = $(a).find('td').eq(column).text();
        const bValue = $(b).find('td').eq(column).text();
        
        if (order === 'asc') {
            return aValue.localeCompare(bValue);
        } else {
            return bValue.localeCompare(aValue);
        }
    });
    
    tbody.empty().append(rows);
}

// ============================================================================
// Local Storage Functions
// ============================================================================

function saveToLocalStorage(key, value) {
    try {
        localStorage.setItem(key, JSON.stringify(value));
        return true;
    } catch (e) {
        console.error('Error saving to localStorage:', e);
        return false;
    }
}

function loadFromLocalStorage(key) {
    try {
        const value = localStorage.getItem(key);
        return value ? JSON.parse(value) : null;
    } catch (e) {
        console.error('Error loading from localStorage:', e);
        return null;
    }
}

// ============================================================================
// Animation Helpers
// ============================================================================

function fadeInElements() {
    $('.fade-in-element').each(function(index) {
        const element = $(this);
        setTimeout(function() {
            element.addClass('fade-in');
        }, index * 100);
    });
}

// ============================================================================
// Smooth Scroll
// ============================================================================

$('a[href^="#"]').on('click', function(e) {
    const target = $(this.getAttribute('href'));
    
    if (target.length) {
        e.preventDefault();
        $('html, body').stop().animate({
            scrollTop: target.offset().top - 70
        }, 1000);
    }
});

// ============================================================================
// Console Welcome Message
// ============================================================================

console.log('%c Hotel Booking System ', 'background: #0d6efd; color: white; font-size: 20px; padding: 10px;');
console.log('%c Developed for Web Technology Assignment ', 'font-size: 12px; color: #666;');
