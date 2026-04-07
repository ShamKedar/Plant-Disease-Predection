const express = require("express");
const uploadRoute = require("./routes/upload");
const cors = require("cors");

const app = express();

// ✅ Enable CORS
app.use(cors());

app.use("/upload", uploadRoute);

app.listen(3000, () => {
    console.log("Server running on port 3000");
});