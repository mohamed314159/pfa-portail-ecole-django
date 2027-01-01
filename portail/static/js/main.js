document.addEventListener('DOMContentLoaded', function() {
    // ===== GESTION DES TOAST (NOTIFICATIONS) =====
    const toastElList = [].slice.call(document.querySelectorAll('.toast'));
    const toastList = toastElList.map(function(toastEl) {
      return new bootstrap.Toast(toastEl, {
        autohide: true,
        delay: 5000
      }).show();
    });
  
    // ===== TOOLTIPS ACTIVATION =====
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
      return new bootstrap.Tooltip(tooltipTriggerEl);
    });
  
    // ===== GESTION DE LA NAVBAR MOBILE =====
    const navbarToggler = document.querySelector('.navbar-toggler');
    const navbarCollapse = document.querySelector('.navbar-collapse');
    
    if (navbarToggler) {
      navbarToggler.addEventListener('click', function() {
        navbarCollapse.classList.toggle('show');
      });
    }
  
    // ===== GESTION DES ABSENCES =====
    const absenceCheckboxes = document.querySelectorAll('.absence-checkbox');
    absenceCheckboxes.forEach(checkbox => {
      checkbox.addEventListener('change', function() {
        const row = this.closest('tr');
        if (this.checked) {
          row.classList.add('table-warning');
        } else {
          row.classList.remove('table-warning');
        }
      });
    });
  
    // ===== CHARGEMENT DYNAMIQUE DES DONNÉES =====
    if (document.getElementById('dashboard-stats')) {
      fetch('/api/dashboard/stats/')
        .then(response => response.json())
        .then(data => {
          document.getElementById('total-courses').textContent = data.total_courses;
          document.getElementById('total-students').textContent = data.total_students;
          document.getElementById('attendance-rate').textContent = data.attendance_rate + '%';
        })
        .catch(error => console.error('Error:', error));
    }
  
    // ===== GESTION DES FORMULAIRES =====
    const forms = document.querySelectorAll('.needs-validation');
    forms.forEach(form => {
      form.addEventListener('submit', function(event) {
        if (!form.checkValidity()) {
          event.preventDefault();
          event.stopPropagation();
        }
        form.classList.add('was-validated');
      }, false);
    });
  
    // ===== DATE PICKER POUR LES RATTRAPAGES =====
    if (document.getElementById('reschedule-date')) {
      flatpickr('#reschedule-date', {
        dateFormat: 'd/m/Y',
        minDate: 'today',
        locale: 'fr'
      });
    }
  
    // ===== ANIMATION DES CARDS =====
    const cards = document.querySelectorAll('.dashboard-card');
    cards.forEach((card, index) => {
      card.style.animationDelay = `${index * 0.1}s`;
      card.classList.add('animated-card');
    });
  });