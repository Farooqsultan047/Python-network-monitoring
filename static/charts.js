let trafficChart;
let ipChart;

// ======================
// API CALLS
// ======================

async function getStats() {
    const res = await fetch("/stats");
    return await res.json();
}

async function getTopIPs() {
    const res = await fetch("/top-ips");
    return await res.json();
}

async function getAlerts() {
    const res = await fetch("/ids-alerts");
    return await res.json();
}

async function getDevices() {
    const res = await fetch("/devices");
    return await res.json();
}

// ======================
// TRAFFIC CHART
// ======================

function initTrafficChart() {
    const ctx = document.getElementById("networkChart").getContext("2d");

    trafficChart = new Chart(ctx, {
        type: "line",
        data: {
            labels: [],
            datasets: [
                {
                    label: "Bytes Sent",
                    data: [],
                    borderColor: "blue",
                    fill: false
                },
                {
                    label: "Bytes Received",
                    data: [],
                    borderColor: "green",
                    fill: false
                }
            ]
        },
        options: {
            responsive: true
        }
    });

    updateTrafficChart();
}

async function updateTrafficChart() {
    const data = await getStats();
    if (!data) return;

    const time = new Date().toLocaleTimeString();

    trafficChart.data.labels.push(time);
    trafficChart.data.datasets[0].data.push(data.bytes_sent);
    trafficChart.data.datasets[1].data.push(data.bytes_recv);

    if (trafficChart.data.labels.length > 10) {
        trafficChart.data.labels.shift();
        trafficChart.data.datasets[0].data.shift();
        trafficChart.data.datasets[1].data.shift();
    }

    trafficChart.update();

    setTimeout(updateTrafficChart, 2000);
}

// ======================
// TOP IP CHART
// ======================

function initIPChart() {
    const ctx = document.getElementById("ipChart").getContext("2d");

    ipChart = new Chart(ctx, {
        type: "bar",
        data: {
            labels: [],
            datasets: [
                {
                    label: "Traffic per IP",
                    data: [],
                    backgroundColor: "orange"
                }
            ]
        },
        options: {
            responsive: true
        }
    });

    updateIPChart();
}

async function updateIPChart() {
    const data = await getTopIPs();
    if (!data) return;

    ipChart.data.labels = data.map(d => d.ip);
    ipChart.data.datasets[0].data = data.map(d => d.traffic);

    ipChart.update();

    setTimeout(updateIPChart, 5000);
}

// ======================
// ALERTS
// ======================

async function loadAlerts() {
    const alerts = await getAlerts();

    const list = document.getElementById("alertsList");
    list.innerHTML = "";

    alerts.forEach(alert => {
        const li = document.createElement("li");
        li.textContent = alert;
        list.appendChild(li);
    });

    setTimeout(loadAlerts, 3000);
}

// ======================
// DEVICES
// ======================

async function loadDevices() {
    const devices = await getDevices();

    const list = document.getElementById("deviceList");
    list.innerHTML = "";

    devices.forEach(device => {
        const li = document.createElement("li");
        li.textContent = `${device.ip} | ${device.mac}`;
        list.appendChild(li);
    });

    setTimeout(loadDevices, 5000);
}

// ======================
// START EVERYTHING
// ======================

window.onload = function () {
    initTrafficChart();
    initIPChart();
    loadAlerts();
    loadDevices();
};