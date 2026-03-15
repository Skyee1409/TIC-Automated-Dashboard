document.addEventListener('DOMContentLoaded', function() {
    const chartDataEl = document.getElementById('chart-data');
    if (chartDataEl) {
        // Fallback to 0 if the data is not provided or invalid
        const completedTasks = parseInt(chartDataEl.getAttribute('data-completed')) || 0;
        const ongoingTasks = parseInt(chartDataEl.getAttribute('data-ongoing')) || 0;
        const pendingTasks = parseInt(chartDataEl.getAttribute('data-pending')) || 0;
        const overdueTasks = parseInt(chartDataEl.getAttribute('data-overdue')) || 0;

        const canvas = document.getElementById('progressChart');
        if (canvas) {
            const ctx = canvas.getContext('2d');
            new Chart(ctx, {
                type: 'doughnut',
                data: {
                    labels: ['Completed', 'Ongoing', 'Pending', 'Overdue'],
                    datasets: [{
                        data: [completedTasks, ongoingTasks, pendingTasks, overdueTasks],
                        backgroundColor: ['#22c55e', '#3b82f6', '#f97316', '#ef4444'],
                        borderWidth: 0,
                        hoverOffset: 10
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        legend: { position: 'bottom', labels: { color: '#94a3b8', font: { size: 12 } } }
                    },
                    cutout: '70%'
                }
            });
        }
    }

    // (Live Update) 30 seconds
    setTimeout(function () {
        location.reload();
    }, 30000);
});
