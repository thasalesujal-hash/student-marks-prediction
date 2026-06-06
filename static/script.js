/**
 * Student Marks Prediction System — Frontend Logic
 */

document.addEventListener('DOMContentLoaded', () => {
    initSliders();
    initFormValidation();
    initResultCharts();
});

/* === Slider Value Display === */
function initSliders() {
    const sliders = document.querySelectorAll('input[type="range"]');
    sliders.forEach(slider => {
        const display = document.getElementById(slider.id + '_value');
        if (display) {
            display.textContent = slider.value;
            slider.addEventListener('input', () => {
                display.textContent = slider.value;
                // Update slider track fill
                const pct = ((slider.value - slider.min) / (slider.max - slider.min)) * 100;
                slider.style.background = `linear-gradient(to right, #4f46e5 0%, #6366f1 ${pct}%, #e2e8f0 ${pct}%)`;
            });
            // Init fill on load
            const pct = ((slider.value - slider.min) / (slider.max - slider.min)) * 100;
            slider.style.background = `linear-gradient(to right, #4f46e5 0%, #6366f1 ${pct}%, #e2e8f0 ${pct}%)`;
        }
    });
}

/* === Form Validation === */
function initFormValidation() {
    const form = document.getElementById('predictionForm');
    if (!form) return;

    form.addEventListener('submit', (e) => {
        const btn = form.querySelector('.btn-predict');
        btn.innerHTML = '<span class="spinner"></span> Predicting...';
        btn.disabled = true;
    });
}

/* === Result Page Charts === */
function initResultCharts() {
    const chartCanvas = document.getElementById('featureChart');
    if (!chartCanvas) return;

    const labels = JSON.parse(chartCanvas.dataset.labels || '[]');
    const values = JSON.parse(chartCanvas.dataset.values || '[]');

    if (labels.length === 0) return;

    const colors = [
        'rgba(79, 70, 229, 0.7)',
        'rgba(99, 102, 241, 0.7)',
        'rgba(6, 182, 212, 0.7)',
        'rgba(16, 185, 129, 0.7)',
        'rgba(245, 158, 11, 0.7)'
    ];

    const borderColors = [
        'rgba(79, 70, 229, 1)',
        'rgba(99, 102, 241, 1)',
        'rgba(6, 182, 212, 1)',
        'rgba(16, 185, 129, 1)',
        'rgba(245, 158, 11, 1)'
    ];

    new Chart(chartCanvas, {
        type: 'bar',
        data: {
            labels: labels.map(l => l.replace('_', ' ')),
            datasets: [{
                label: 'Feature Importance',
                data: values.map(v => Math.abs(v)),
                backgroundColor: colors,
                borderColor: borderColors,
                borderWidth: 2,
                borderRadius: 8,
                borderSkipped: false
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false },
                tooltip: {
                    backgroundColor: 'rgba(255, 255, 255, 0.95)',
                    titleColor: '#1a202c',
                    bodyColor: '#4a5568',
                    borderColor: '#e2e8f0',
                    borderWidth: 1,
                    cornerRadius: 8,
                    padding: 12,
                    titleFont: { family: 'Inter', weight: '600' },
                    bodyFont: { family: 'Inter' }
                }
            },
            scales: {
                x: {
                    ticks: { color: '#4a5568', font: { family: 'Inter', size: 11 } },
                    grid: { color: '#f0f0f0' }
                },
                y: {
                    ticks: { color: '#4a5568', font: { family: 'Inter', size: 11 } },
                    grid: { color: '#f0f0f0' }
                }
            },
            animation: {
                duration: 1200,
                easing: 'easeOutQuart'
            }
        }
    });
}
