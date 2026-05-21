import express from "express";
import { exec } from "child_process";
import path from "path";

const router = express.Router();

// =====================================
// DEVICES API
// =====================================
router.get("/devices", (req, res) => {

    const scriptPath = path.join(
        process.cwd(),
  
        "deviceScanner.py"
    );

    exec(

        `python "${scriptPath}"`,

        {
            maxBuffer: 1024 * 1024 * 10
        },

        (err, stdout, stderr) => {

            // TERMINAL LOG
            console.log("DEVICES STDOUT:", stdout);
            console.log("DEVICES STDERR:", stderr);

            // EXEC ERROR
            if (err) {

                return res.status(500).json({

                    success: false,
                    error: err.message,
                    stderr: stderr
                });
            }

            try {

                const cleaned =
                stdout.toString().trim();

                const data =
                JSON.parse(cleaned);

                return res.json({

                    success: true,
                    devices: data
                });

            } catch (e) {

                return res.status(500).json({

                    success: false,
                    error: "JSON Parse Error",
                    raw: stdout,
                    parseError: e.message
                });
            }
        }
    );
});

// =====================================
// NETWORK STATS API
// =====================================
router.get("/stats", (req, res) => {

    const scriptPath = path.join(
        process.cwd(),
   
        "monitor.py"
    );

    exec(

        `python "${scriptPath}"`,

        (err, stdout, stderr) => {

            console.log("STATS STDERR:", stderr);

            if (err) {

                return res.status(500).json({

                    success: false,
                    error: err.message
                });
            }

            try {

                const cleaned =
                stdout.toString().trim();

                const data =
                JSON.parse(cleaned);

                return res.json(data);

            } catch (e) {

                return res.status(500).json({

                    success: false,
                    error: "Stats Parse Error",
                    raw: stdout
                });
            }
        }
    );
});

// =====================================
// CONNECTIONS API
// =====================================
router.get("/connections", (req, res) => {

    const scriptPath = path.join(
        process.cwd(),
      
        "connections.py"
    );

    exec(

        `python "${scriptPath}"`,

        {
            maxBuffer: 1024 * 1024 * 10
        },

        (err, stdout, stderr) => {

            console.log("CONNECTION STDERR:", stderr);

            if (err) {

                return res.status(500).json({

                    success: false,
                    error: err.message
                });
            }

            try {

                const cleaned =
                stdout.toString().trim();

                const data =
                JSON.parse(cleaned);

                return res.json(data);

            } catch (e) {

                return res.status(500).json({

                    success: false,
                    error: "Connections Parse Error",
                    raw: stdout,
                    parseError: e.message
                });
            }
        }
    );
});

// =====================================
// IDS ALERTS API
// =====================================
router.get("/alerts", (req, res) => {

    const scriptPath = path.join(
        process.cwd(),
   
        "ids.py"
    );

    exec(

        `python "${scriptPath}"`,

        (err, stdout, stderr) => {

            console.log("ALERT STDERR:", stderr);

            if (err) {

                return res.status(500).json({

                    success: false,
                    error: err.message
                });
            }

            try {

                const cleaned =
                stdout.toString().trim();

                const data =
                JSON.parse(cleaned);

                return res.json(data);

            } catch (e) {

                return res.status(500).json({

                    success: false,
                    error: "Alerts Parse Error",
                    raw: stdout
                });
            }
        }
    );
});

export default router;