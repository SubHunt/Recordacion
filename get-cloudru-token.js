// Скрипт для получения IAM токена Cloud.ru
const https = require("https");

const keyId = "b9c80f7896229baeae7fd7e17a2ec9e3";
const keySecret = "5cc2d4ed077b3e2f8a12cea9ea74e610";

console.log("Попытка получить IAM токен Cloud.ru...");

// Cloud.ru IAM API endpoint
const options = {
    hostname: "iam.cloud.ru",
    path: "/iam/v1/tokens",
    method: "POST",
    headers: {
        "Content-Type": "application/json",
    },
};

const postData = JSON.stringify({
    auth: {
        identity: {
            methods: ["api_key"],
            api_key: {
                id: keyId,
                secret: keySecret,
            },
        },
    },
});

const req = https.request(options, (res) => {
    console.log(`Статус: ${res.statusCode}`);

    let data = "";
    res.on("data", (chunk) => {
        data += chunk;
    });

    res.on("end", () => {
        try {
            const response = JSON.parse(data);
            if (response.token) {
                console.log("IAM токен получен успешно!");
                console.log("Токен:", response.token);
                console.log("Используйте этот токен для Docker login:");
                console.log(
                    `echo "${response.token}" | docker login svmatofonov.cr.cloud.ru -u "_json_key" --password-stdin`
                );
            } else {
                console.log("Ошибка в ответе:", response);
            }
        } catch (e) {
            console.log("Ошибка парсинга JSON:", e.message);
            console.log("Ответ сервера:", data);
        }
    });
});

req.on("error", (e) => {
    console.error(`Ошибка запроса: ${e.message}`);
});

req.write(postData);
req.end();
