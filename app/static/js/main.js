async function acionarLuz(comodo, estado) {
    const status = document.getElementById("status");

    status.innerText = "Enviando comando...";

    try {
        const resposta = await fetch("/acionar", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                comodo: comodo,
                estado: estado
            })
        });

        const dados = await resposta.json();

        status.innerText = dados.mensagem;

        atualizarBotoes(comodo, estado);

    } catch (erro) {
        status.innerText = "Erro ao comunicar com o servidor";
    }
}

function atualizarBotoes(comodo, estado) {
    const btnOn = document.getElementById(`${comodo}-on`);
    const btnOff = document.getElementById(`${comodo}-off`);

    btnOn.classList.remove("on");
    btnOff.classList.remove("off");

    if (estado === "on") {
        btnOn.classList.add("on");
        btnOff.classList.add("off");
    }
}