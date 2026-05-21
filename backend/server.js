import express from "express";
import mongoose from "mongoose";
import cors from "cors";

import authRoutes from "./routes/authRoutes.js";
import deviceRoutes from "./routes/deviceRoutes.js";

import path from "path";
import { fileURLToPath } from "url";

const app = express();
const PORT = 5000;

// =====================================
// PATH FIX
// =====================================
const __filename = fileURLToPath(import.meta.url);

const __dirname = path.dirname(__filename);

// =====================================
// MIDDLEWARE
// =====================================
app.use(cors({
    origin: "*"
}));

app.use(express.json());

// =====================================
// STATIC FRONTEND
// =====================================
app.use(
    express.static(
        path.join(__dirname, "../templates")
    )
);

// =====================================
// API ROUTES
// =====================================

// AUTH
app.use("/api/auth", authRoutes);

// DEVICES + STATS + CONNECTIONS + ALERTS
app.use("/api", deviceRoutes);

// =====================================
// FRONTEND ROUTES
// =====================================

// LOGIN PAGE
app.get("/", (req, res) => {

    res.sendFile(
        path.join(
            __dirname,
            "../templates/index.html"
        )
    );
});

// DASHBOARD PAGE
app.get("/dashboard", (req, res) => {

    res.sendFile(
        path.join(
            __dirname,
            "../templates/dashboard.html"
        )
    );
});

// =====================================
// DATABASE CONNECTION
// =====================================
// =====================================
// DATABASE CONNECTION
// =====================================
mongoose.connect(
    "mongodb://127.0.0.1:27017/networkdb"
)

.then(() => {

    console.log("✅ MongoDB Connected");
})

.catch((err) => {

    console.log(
        "❌ MongoDB Error:",
        err.message
    );
});

// =====================================
// TEST ROUTE
// =====================================
app.get("/api/test", (req, res) => {

    res.json({
        success: true,
        message: "Backend Working"
    });
});

// =====================================
// 404 HANDLER
// =====================================
app.use((req, res) => {

    res.status(404).json({
        success: false,
        error: "Route Not Found"
    });
});

// =====================================
// SERVER START
// =====================================
app.listen(PORT, () => {

    console.log(
        `🚀 Server running on:
http://127.0.0.1:${PORT}`
    );
});