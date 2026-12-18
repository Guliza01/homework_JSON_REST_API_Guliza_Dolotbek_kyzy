function makeRequest(url, csrfToken, body, onload) {
    const xhr = new XMLHttpRequest();
    xhr.open('POST', url);
    xhr.setRequestHeader("X-CSRFToken", csrfToken);
    xhr.setRequestHeader("Content-Type", "application/json");
    xhr.onload = onload;
    xhr.send(body);
}

function onClick(event) {
    event.preventDefault();
    const link = event.currentTarget;

    const firstNumber = document.getElementById('numberA');
    const secondNumber = document.getElementById('numberB');
    const numbers = JSON.stringify({
        'A': firstNumber.value,
        'B': secondNumber.value
        });

    const url = `/api/${link.id}/`;

    const cookies = document.cookie.split('; ');
    const csrfCookie = cookies.find(item => item.startsWith('csrftoken='));
    const csrfToken = csrfCookie?.split('=')[1];

    makeRequest(url, csrfToken, numbers, (event)=>{
        const xhr = event.target;

        if (xhr.status === 200){
            console.log(xhr.status, xhr.response);
            const data = JSON.parse(xhr.response);
            const answerInput = document.getElementById('answer');
            answerInput.style.color = 'green';
            answerInput.textContent = data.answer;
        }else if (xhr.status === 400){
            console.log(xhr.status, xhr.response);
            const data = JSON.parse(xhr.response);
            const answerInput = document.getElementById('answer');
            answerInput.style.color = 'red';
            answerInput.textContent = data.error;
        }
    })
}

window.addEventListener('load', ()=>{
    const buttons = document.querySelectorAll(".btn-solid");
    buttons.forEach((button)=>{
        button.addEventListener('click', onClick);
        console.log('Button:', button);
    });
})