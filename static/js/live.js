document.addEventListener('DOMContentLoaded', function() {
    // Canvas Element
    const canvas = document.getElementById('liveProgressChart');
    let chartInstance = null;

    if (canvas) {
        const ctx = canvas.getContext('2d');
        
        // Initial Empty Chart Create करा
        chartInstance = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['Completed', 'Ongoing', 'Pending', 'Overdue'],
                datasets: [{
                    data: [0, 0, 0, 0], // Starting values
                    backgroundColor: ['#22c55e', '#3b82f6', '#f97316', '#ef4444'],
                    borderWidth: 0,
                    spacing: 10
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { position: 'bottom', labels: { color: '#94a3b8', padding: 20, font: { size: 14, weight: 'bold' } } }
                },
                cutout: '80%'
            }
        });
    }

    // Timer UI & Fetch API Logic
    let seconds = 0;
    const timerEl = document.getElementById('timer');

    function fetchLiveData() {
        // Fetch API वापरून बॅकएंड API ला कॉल करणे
        fetch('/api/live/')
            .then(response => response.json())
            .then(data => {
                console.log("Data Received:", data);

                // १. HTML मधील नंबर्स अपडेट करणे (ID च्या मदतीने)
                document.getElementById('total-tasks').innerText = data.total_tasks;
                document.getElementById('completed-tasks').innerText = data.completed_tasks;
                document.getElementById('pending-tasks').innerText = data.pending_tasks;

                // २. चार्ट (Graph) डेटा अपडेट करणे
                if (chartInstance) {
                    chartInstance.data.datasets[0].data = [
                        data.completed_tasks, 
                        data.ongoing_tasks, 
                        data.pending_tasks, 
                        data.overdue_tasks
                    ];
                    chartInstance.update(); // चार्ट रिफ्रेश (पेज रिफ्रेश न करता)
                }

                // टाइमर रिसेट
                seconds = 0;
            })
            .catch(error => console.error('Error fetching live data:', error));
    }

    // पहिल्यांदा पेज लोड झाल्यावर लगेच डेटा आणा
    fetchLiveData();

    // दर सेकंदाला टाइमर अपडेट करा आणि ३० सेकंद झाले की Fetch API कॉल करा
    setInterval(() => {
        seconds++;
        if (timerEl) {
            timerEl.innerText = seconds + "s ago";
        }
        
        // ३० सेकंदांनंतर पेज रिलोड न करता फक्त डेटा आणा
        if (seconds >= 30) {
            fetchLiveData(); 
        }
    }, 1000);
});
