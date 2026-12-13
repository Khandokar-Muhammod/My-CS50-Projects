<script>
const ctx = document.getElementById('spendingChart').getContext('2d');
const spendingChart = new Chart(ctx, {
    type: 'line', // Changed from 'bar' to 'line'
    data: {
        labels: {{ labels | safe }},
        datasets: [{
            label: 'Expenses by Day',
            data: {{ data | safe }},
            borderColor: 'rgba(255, 99, 132, 1)', // Line color
            backgroundColor: 'rgba(255, 99, 132, 0.2)', // Area under the line (optional)
            fill: true, // Fill the area under the line
            tension: 0.4, // Curves for smoothness
            pointBackgroundColor: 'rgba(255, 99, 132, 1)', // Point color
            pointBorderColor: '#fff', // Point border color
            pointHoverBackgroundColor: '#fff', // Hover color
            pointHoverBorderColor: 'rgba(255, 99, 132, 1)' // Hover border color
        }]
    },
    options: {
        responsive: true,
        scales: {
            y: { beginAtZero: true }
        }
    }
});
</script>
