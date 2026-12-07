# compress_numbers

[Демонстрация на GitHub Pages](https://forecastych.github.io/compress-numbers/) · [Проверки в GitHub Actions](https://github.com/Forecastych/compress-numbers/actions/workflows/tests.yml)

Функция возвращает новый список с первым числом из каждой серии равных соседних элементов. Входные данные сохраняются без изменений.

```python
from compress_numbers import compress_numbers

assert compress_numbers([1, 1, 2, 2, 3]) == [1, 2, 3]
assert compress_numbers([0, 0, 1, 1, 0]) == [0, 1, 0]
```

Алгоритм проходит входную последовательность один раз за `O(n)` и использует `O(1)` дополнительной памяти без учёта результата. Числа сравниваются по правилам Python. Например, `1.0` и `1` входят в одну серию, а каждое значение `NaN` образует свою серию.

## Автотесты

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

В [наборе тестов](test_compress_numbers.py) 16 сценариев. Среди них пустой ввод, один элемент, порядок и повторы через промежуток, новый список и сохранение входных данных, дробные числа, бесконечности, `NaN` и серия из 10 000 одинаковых значений. CI запускает тесты на Python 3.13 при `push` и `pull_request`.
