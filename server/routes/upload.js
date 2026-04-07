const express = require("express");
const multer = require("multer");
const axios = require("axios");
const FormData = require("form-data");
const fs = require("fs");

const router = express.Router();
const upload = multer({ dest: "uploads/" });

router.post("/", upload.single("image"), async (req, res) => {
    try {
        const form = new FormData();
        form.append("file", fs.createReadStream(req.file.path));

        const response = await axios.post("http://127.0.0.1:5000/predict", form, {
            headers: form.getHeaders(),
        });

        /*  USE THIS CODE IF USING THE DOCKER
        const response = await axios.post("http://backend:5000/predict", form, {
            headers: form.getHeaders(),
        });
        */

        res.json(response.data);
    } catch (err) {
        res.status(500).send("Error");
    }
});

module.exports = router;