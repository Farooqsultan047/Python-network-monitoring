import express from "express";
import { exec } from "child_process";

const router = express.Router();

// GET ALL DEVICES
router.get("/devices", (req, res) => {
    // Python script run kar rahe hain
    exec("python deviceScanner.py", (err, stdout, stderr) => {
        if (err) {
            return res.status(500).json({ error: err.message });
        }

        try {
            const devices = JSON.parse(stdout);
            res.json(devices);
        } catch (e) {
            res.status(500).json({ error: "Invalid Python output" });
        }
    });
});

export default router;