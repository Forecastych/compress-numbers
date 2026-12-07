const examples = {
  zero: {
    numbers: [0, 0, 1, 1, 0],
    note: 'Последний ноль остаётся, потому что между нулями есть единица.',
  },
  runs: {
    numbers: [1, 1, 2, 2, 3],
    note: 'Из каждой серии остаётся первое число. Одиночная тройка тоже сохраняется.',
  },
  empty: {
    numbers: [],
    note: 'Для пустого массива функция возвращает новый пустой список.',
  },
};

const options = document.querySelector('.example-options');
const buttons = [...options.querySelectorAll('button')];
const input = document.querySelector('#numbers-input');
const output = document.querySelector('#numbers-output');
const note = document.querySelector('#example-note');

function renderArray(container, values) {
  const left = document.createElement('span');
  left.className = 'bracket';
  left.setAttribute('aria-hidden', 'true');
  left.textContent = '[';
  const right = left.cloneNode();
  right.textContent = ']';

  const tokens = values.map(({ number, duplicate, group }) => {
    const token = document.createElement(duplicate ? 'del' : 'span');
    token.className = `token tone-${group % 3}`;
    if (duplicate) token.classList.add('duplicate');
    token.textContent = number;
    return token;
  });

  container.replaceChildren(left, ...tokens, right);
  if (values.length === 0) {
    const empty = document.createElement('span');
    empty.className = 'sr-only';
    empty.textContent = 'Пустой массив';
    container.append(empty);
  }
}

function showExample(key) {
  const example = examples[key];
  let group = -1;
  const values = example.numbers.map((number, index, numbers) => {
    const duplicate = index > 0 && number === numbers[index - 1];
    if (!duplicate) group += 1;
    return { number, duplicate, group };
  });

  renderArray(input, values);
  renderArray(output, values.filter(({ duplicate }) => !duplicate));
  note.textContent = example.note;
}

for (const button of buttons) {
  button.addEventListener('click', () => {
    for (const option of buttons) {
      option.setAttribute('aria-pressed', String(option === button));
    }
    showExample(button.dataset.example);
  });
}

options.hidden = false;
