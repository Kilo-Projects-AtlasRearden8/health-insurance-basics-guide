// Health Insurance Basics for Healthcare Workers
// Asdale Dynamics, LLC — site/js/script.js

(function () {
  'use strict';

  // Highlight the current page in the navigation
  var current = window.location.pathname.split('/').pop() || 'index.html';
  var links = document.querySelectorAll('.nav a');
  links.forEach(function (link) {
    var href = link.getAttribute('href');
    if (href === current) {
      link.classList.add('active');
    }
  });

  // Convenience print button on the claim tracker page
  var printBtn = document.querySelector('.no-print-button button');
  if (printBtn) {
    printBtn.addEventListener('click', function () {
      window.print();
    });
  }
})();
