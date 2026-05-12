import express from "express";
import mongoose from "mongoose";
import authRoutes from "./routes/authRoutes.js";

const app = express();

app.use(express.json());

// Routes
app.use("/api/auth", authRoutes);

// DB connect
mongoose.connect("mongodb://127.0.0.1:27017/networkdb");

// server start
app.listen(5000, () => {
  console.log("Server running on port 5000");
});