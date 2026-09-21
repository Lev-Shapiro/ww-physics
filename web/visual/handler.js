// State: 100 missiles, 50 launched
// 20 ms after 50 objects (missiles) changed their position
// Minimal necessary data is transmitted over to be handled by the handler.js

const socket = new WebSocket("ws://localhost:8765");

let userId;

socket.onopen = () => {
    userId = createRandomId();

    console.log("Connected");
    socket.send(userId);
};

socket.onmessage = (event) => {
    const [objectType, objectId, x, y, z] = parseSignal(event.data);
    setMissile(objectId, x, y, z);
};

socket.onclose = () => console.log("Disconnected");
socket.onerror = (err) => console.error("Error:", err);

const createRandomId = () => Math.random() * 1000 + 1;
const parseSignal = (data) => data.split("/").split(",");

const setMissile = (missileId, x, y, z) => {
    const element = document.getElementById(`missile_${missileId}`) || createMissile(missileId);

    element.style.left = `${z}px`;
    element.style.top = `${y}px`;
}

const createMissile = (missileId) => {
    const missileEl = document.createElement("img");
    missileEl.src = "./israel_missile.png";
    missileEl.style.position = "absolute";

    document.body.appendChild(missileId);
}