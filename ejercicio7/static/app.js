const salida = document.getElementById("salida");
const modal = document.getElementById("modal");
const cerrarModal = document.getElementById("cerrar-modal");

document.getElementById("btn-listar").addEventListener("click", async () => {
    const res = await fetch("/equipos");
    const data = await res.json();
    salida.textContent = JSON.stringify(data, null, 2);
});

document.getElementById("btn-agregar").addEventListener("click", () => {
    modal.style.display = "block";
});

cerrarModal.addEventListener("click", () => {
    modal.style.display = "none";
});

document.getElementById("form-equipo").addEventListener("submit", async (e) => {
    e.preventDefault();
    const equipo = {
        nombre: document.getElementById("nombre").value,
        ciudad: document.getElementById("ciudad").value,
        nivelAtaque: parseInt(document.getElementById("ataque").value),
        nivelDefensa: parseInt(document.getElementById("defensa").value)
    };

    const res = await fetch("/equipos", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(equipo)
    });
    const data = await res.json();
    salida.textContent = "Equipo agregado:\n" + JSON.stringify(data, null, 2);
    modal.style.display = "none";
});

document.getElementById("btn-buscar").addEventListener("click", async () => {
    const id = document.getElementById("buscar-id").value;
    if (!id) {
        alert("Ingrese un ID valido");
        return;
    }
    const res = await fetch(`/equipos/${id}`);
    if (res.status === 404) {
        salida.textContent = "Equipo no encontrado";
    } else {
        const data = await res.json();
        salida.textContent = JSON.stringify(data, null, 2);
    }
});
