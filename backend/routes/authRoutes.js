import express from "express";
import { register, login } from "../controllers/authController.js";
import {
  verifyToken,
  isAdmin,
} from "../middleware/authMiddleware.js";

const router = express.Router();


// =======================
// PUBLIC ROUTES
// =======================

// Register User
router.post("/register", register);

// Login User
router.post("/login", login);


// =======================
// PROTECTED ROUTES
// =======================

// User Profile Route
router.get("/profile", verifyToken, (req, res) => {
  res.json({
    success: true,
    message: "Authorized User",
    user: req.user,
  });
});


// =======================
// ADMIN ROUTE
// =======================

router.get("/admin", verifyToken, isAdmin, (req, res) => {
  res.json({
    success: true,
    message: "Welcome Admin",
  });
});


export default router;