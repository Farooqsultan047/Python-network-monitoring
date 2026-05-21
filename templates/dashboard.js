// =====================================
// AUTH CHECK
// =====================================

if (!localStorage.getItem("token")) {

    window.location.href = "index.html";
}

// =====================================
// LOGOUT
// =====================================

function logout() {

    localStorage.removeItem("token");

    window.location.href = "index.html";
}

// =====================================
// NETWORK CHART
// =====================================

const networkChart =
new Chart(

    document.getElementById("networkChart"),

    {

        type: "line",

        data: {

            labels: [],

            datasets: [{

                label: "Network Traffic",

                data: [],

                borderColor: "#38bdf8",

                backgroundColor:
                "rgba(56,189,248,0.2)",

                tension: 0.4,

                borderWidth: 3,

                fill: true
            }]
        },

        options: {

            responsive: true,

            maintainAspectRatio: false
        }
    }
);

// =====================================
// DEVICE CHART
// =====================================

const ipChart =
new Chart(

    document.getElementById("ipChart"),

    {

        type: "bar",

        data: {

            labels: [],

            datasets: [{

                label: "Detected Devices",

                data: [],

                backgroundColor: "#22c55e"
            }]
        },

        options: {

            responsive: true,

            maintainAspectRatio: false
        }
    }
);

// =====================================
// LOAD DEVICES
// =====================================

async function loadDevices() {

    try {

        const res =
        await fetch(
            "http://127.0.0.1:5000/api/devices"
        );

        const response =
        await res.json();

        console.log(
            "API RESPONSE:",
            response
        );

        // =====================================
        // SAFE DATA NORMALIZATION
        // =====================================

        const devices =

            Array.isArray(response)
            ? response
            : response?.devices ||
              response?.data?.devices ||
              [];

        // =====================================
        // DOM
        // =====================================

        const list =
        document.getElementById(
            "deviceList"
        );

        const count =
        document.getElementById(
            "deviceCount"
        );

        if (!list || !count) {

            console.log(
                "DOM ELEMENTS MISSING"
            );

            return;
        }

        // CLEAR OLD DATA

        list.innerHTML = "";

        // DEVICE COUNT

        count.innerText =
        devices.length;

        // =====================================
        // NO DEVICES
        // =====================================

        if (devices.length === 0) {

            list.innerHTML = `

                <li style="
                    color:#ef4444;
                    padding:10px;
                ">
                    No Devices Found
                </li>
            `;

            return;
        }

        // =====================================
        // DEVICE LOOP
        // =====================================

        devices.forEach(device => {

            const li =
            document.createElement("li");

            li.innerHTML = `

                <div class="device-box">

                    <p>
                        <b>IP:</b>
                        ${device.ip || "N/A"}
                    </p>

                    <p>
                        <b>MAC:</b>
                        ${device.mac || "N/A"}
                    </p>

                    <p>
                        <b>HOSTNAME:</b>
                        ${device.hostname || "Unknown"}
                    </p>

                    <p>
                        <b>Status:</b>
                        🟢 ${device.status || "Online"}
                    </p>

                </div>
            `;

            list.appendChild(li);
        });

        // =====================================
        // UPDATE BAR CHART
        // =====================================

        ipChart.data.labels =
        devices.map(d => d.ip);

        ipChart.data.datasets[0].data =
        devices.map(() => 1);

        ipChart.update();

    }
    catch (err) {

        console.log(
            "LOAD DEVICES ERROR:",
            err
        );

        const list =
        document.getElementById(
            "deviceList"
        );

        if (list) {

            list.innerHTML = `

                <li style="
                    color:red;
                    padding:10px;
                ">
                    Failed To Load Devices
                </li>
            `;
        }
    }
}

// =====================================
// LOAD ALERTS
// =====================================

function loadAlerts() {

    const alerts = [

        "🟢 Monitoring Active",

        "✅ Network Stable",

        "🚨 No Threat Detected",

        "📡 Live Scan Running"
    ];

    const list =
    document.getElementById(
        "alertsList"
    );

    if (!list) return;

    list.innerHTML = "";

    alerts.forEach(alert => {

        const li =
        document.createElement("li");

        li.innerHTML = `

            <div style="
                background:#111827;
                padding:12px;
                border-radius:10px;
                margin-bottom:10px;
                border-left:4px solid #38bdf8;
            ">
                ${alert}
            </div>
        `;

        list.appendChild(li);
    });
}

// =====================================
// UPDATE TRAFFIC
// =====================================

function updateTraffic() {

    const time =
    new Date()
    .toLocaleTimeString();

    const traffic =
    Math.floor(
        Math.random() * 100
    );

    networkChart.data.labels.push(
        time
    );

    networkChart.data.datasets[0]
    .data.push(traffic);

    // KEEP LAST 10 VALUES

    if (
        networkChart.data.labels.length
        > 10
    ) {

        networkChart.data.labels.shift();

        networkChart.data.datasets[0]
        .data.shift();
    }

    networkChart.update();
}

// =====================================
// INIT
// =====================================

window.onload = () => {

    loadDevices();

    loadAlerts();

    updateTraffic();

    // AUTO REFRESH

    setInterval(
        loadDevices,
        5000
    );

    setInterval(
        updateTraffic,
        2000
    );
};